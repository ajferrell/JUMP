import { api } from '../../api/client'
import { getApiErrorMessage } from '../../api/errors'
import type { components } from '../../api/schema'

export type Customer = components['schemas']['CustomerRead']
export type CustomerCreate = components['schemas']['CustomerCreate']
export type CustomerUpdate = components['schemas']['CustomerUpdate']

export async function listCustomers(): Promise<Customer[]> {
  const { data, error, response } = await api.GET('/api/v1/customers')

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}

export async function createCustomer(input: CustomerCreate): Promise<Customer> {
  const { data, error, response } = await api.POST('/api/v1/customers', {
    body: input,
  })

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}

export async function updateCustomer(
  customerId: string,
  input: CustomerUpdate,
): Promise<Customer> {
  const { data, error, response } = await api.PUT(
    '/api/v1/customers/{customer_id}',
    {
      params: { path: { customer_id: customerId } },
      body: input,
    },
  )

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}

export async function deactivateCustomer(customerId: string): Promise<Customer> {
  const { data, error, response } = await api.DELETE(
    '/api/v1/customers/{customer_id}',
    {
      params: { path: { customer_id: customerId } },
    },
  )

  if (!data) {
    throw new Error(getApiErrorMessage(error, response))
  }

  return data
}
