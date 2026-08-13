import { api } from '../../api/client'
import { getApiErrorMessage } from '../../api/errors'
import type { components } from '../../api/schema'

export type Transaction = components['schemas']['TransactionRead']
export type TransferCreate = components['schemas']['TransferCreate']

export type TransactionFilters = {
  startDate?: string
  type?: string
}

export async function listTransactions(
  filters: TransactionFilters = {},
): Promise<Transaction[]> {
  const { data, error, response } = await api.GET('/api/v1/transactions', {
    params: {
      query: {
        start_date: filters.startDate || undefined,
        type: filters.type || undefined,
      },
    },
  })

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}

export async function transferFunds(input: TransferCreate): Promise<Transaction> {
  const { data, error, response } = await api.POST(
    '/api/v1/transactions/transfer',
    { body: input },
  )

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}
