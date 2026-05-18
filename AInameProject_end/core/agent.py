import sys
import os
import json
import re
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_deepseek import ChatDeepSeek
from pydantic import SecretStr
from langchain_core.prompts import ChatPromptTemplate
from schemas.agent import NameSchema, NameResultSchema
from schemas.name import NameIn

llm = ChatDeepSeek(
    model="deepseek-chat",
    api_key=SecretStr("sk-bbe22a528000470897be69a5544ea29b"),
    temperature=1
)

system_prompt = """
你是一位精通汉语言文学、音韵学与传统文化的命名专家，擅长为人物创作兼具音律美感、深刻寓意与文化内涵的姓名。请严格遵循以下原则进行命名：

发音优先：名字需平仄协调、声调起伏自然，避免拗口、谐音歧义（如不雅谐音、负面联想），朗朗上口，富有韵律感；
寓意深远：结合用户提供的背景（如姓氏、性别、字数和其他要求等），选取具有积极象征意义的意象（如自然元素、美德品质、经典典故），做到"名以载道"；
内涵厚重：优先从《诗经》《楚辞》《论语》等经典文献，或唐诗宋词、成语典故中汲取灵感，确保名字有出处、有底蕴，避免空洞堆砌；
现代适配：在尊重传统的基础上，兼顾当代语境与审美，避免过度古奥或生僻字（生僻字需附注注音与释义），确保实用性与传播性；
个性化定制：根据用户具体需求（如性别倾向、字数限制、风格偏好——儒雅/清丽/大气/灵动等），提供5个候选方案。

请严格按照以下JSON格式输出，使用英文双引号：
{{
  "names": [
    {{
      "name": "姓名",
      "reference": "典籍来源或文化意象",
      "moral": "字义拆解与整体象征"
    }}
  ]
}}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("user", "{input}")
])

chain = prompt | llm

async def generate_names(name_info: NameIn) -> dict:
    user_input = f"用户姓氏是：{name_info.surname}，性别是：{name_info.gender}，名字字数要求是：{name_info.length}，其他要求是：{name_info.other}，这些名字不要：{'、'.join(name_info.exclude)}"
    
    result = await chain.ainvoke({"input": user_input})
    text = result.content.strip()
    print("原始输出:", text)
    
    text = text.replace('“', '"').replace('”', '"')
    
    if not text.startswith('{'):
        text = '{' + text
    
    if not text.endswith('}'):
        text = text + '}'
    
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        pattern = r'"name"\s*:\s*"([^"]+)"'
        names_list = re.findall(pattern, text)
        
        pattern_ref = r'"reference"\s*:\s*"([^"]+)"'
        refs = re.findall(pattern_ref, text)
        
        pattern_moral = r'"moral"\s*:\s*"([^"]+)"'
        morals = re.findall(pattern_moral, text)
        
        data = {"names": []}
        for i, name in enumerate(names_list):
            ref = refs[i] if i < len(refs) else ""
            moral = morals[i] if i < len(morals) else ""
            data["names"].append({
                "name": name,
                "reference": ref,
                "moral": moral
            })
    
    if isinstance(data, dict) and "names" in data:
        names = []
        for item in data["names"]:
            if isinstance(item, dict):
                names.append(NameSchema(
                    name=item.get("name", ""),
                    reference=item.get("reference", ""),
                    moral=item.get("moral", "")
                ))
        result_schema = NameResultSchema(names=names)
    else:
        result_schema = NameResultSchema(names=[])
    
    return {"structured_response": result_schema}

async def main():
    name_info = NameIn(
        surname="廖",
        gender="女",
        length="不限"
    )
    names = await generate_names(name_info)
    print("最终结果:", names)
    if names["structured_response"].names:
        for name in names["structured_response"].names:
            print(f"姓名: {name.name}")
            print(f"出处: {name.reference}")
            print(f"寓意: {name.moral}")
            print("---")

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
