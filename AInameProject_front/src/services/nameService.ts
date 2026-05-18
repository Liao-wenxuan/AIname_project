import request from '../utils/request'
import type { NameIn, NameOut } from '../types'

export const nameService = {
  generate: async (data: NameIn): Promise<NameOut> => {
    return await request.post('/name/', data)
  },
}
