import { api } from '../../api/client'
import { getApiErrorMessage } from '../../api/errors'
import type { components } from '../../api/schema'

export type Account = components['schemas']['AccountRead']
export type AccountCreate = components['schemas']['AccountCreate']

export type AccountFilters = {
  branchId?: string
  minBalance?: string
}

export async function listAccounts(filters: AccountFilters = {}): Promise<Account[]> {
  const { data, error, response } = await api.GET('/api/v1/accounts', {
    params: {
      query: {
        branch_id: filters.branchId || undefined,
        min_balance: filters.minBalance || undefined,
      },
    },
  })

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}

export async function createAccount(input: AccountCreate): Promise<Account> {
  const { data, error, response } = await api.POST('/api/v1/accounts', {
    body: input,
  })

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}
