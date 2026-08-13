import { useEffect, useState, type FormEvent } from 'react'
import {
  createCustomer,
  deactivateCustomer,
  listCustomers,
  updateCustomer,
  type Customer,
} from './customerApi'

const dateFormatter = new Intl.DateTimeFormat(undefined, {
  year: 'numeric',
  month: 'short',
  day: 'numeric',
})

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : 'Something went wrong.'
}

export function CustomersPage() {
  const [customers, setCustomers] = useState<Customer[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [isSaving, setIsSaving] = useState(false)
  const [deactivatingId, setDeactivatingId] = useState<string | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [notice, setNotice] = useState<string | null>(null)

  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [editingCustomer, setEditingCustomer] = useState<Customer | null>(null)

  useEffect(() => {
    void loadCustomers()
  }, [])

  async function loadCustomers() {
    setIsLoading(true)
    setError(null)

    try {
      setCustomers(await listCustomers())
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsLoading(false)
    }
  }

  function startEditing(customer: Customer) {
    setEditingCustomer(customer)
    setName(customer.name)
    setEmail(customer.email)
    setError(null)
    setNotice(null)
  }

  function clearForm() {
    setEditingCustomer(null)
    setName('')
    setEmail('')
  }

  async function saveCustomer(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setIsSaving(true)
    setError(null)
    setNotice(null)

    try {
      const input = { name, email }
      const savedCustomer = editingCustomer
        ? await updateCustomer(editingCustomer.id, input)
        : await createCustomer(input)

      if (editingCustomer) {
        setCustomers((current) =>
          current.map((customer) =>
            customer.id === savedCustomer.id ? savedCustomer : customer,
          ),
        )
        setNotice(`${savedCustomer.name} was updated.`)
      } else {
        setCustomers((current) => [...current, savedCustomer])
        setNotice(`${savedCustomer.name} was created.`)
      }

      clearForm()
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsSaving(false)
    }
  }

  async function handleDeactivate(customer: Customer) {
    if (!window.confirm(`Deactivate ${customer.name}?`)) {
      return
    }

    setDeactivatingId(customer.id)
    setError(null)
    setNotice(null)

    try {
      const deactivatedCustomer = await deactivateCustomer(customer.id)

      setCustomers((current) =>
        current.map((existing) =>
          existing.id === deactivatedCustomer.id ? deactivatedCustomer : existing,
        ),
      )

      if (editingCustomer?.id === deactivatedCustomer.id) {
        clearForm()
      }

      setNotice(`${deactivatedCustomer.name} was deactivated.`)
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setDeactivatingId(null)
    }
  }

  return (
    <div className="customer-layout">
      <section className="panel list-panel" aria-labelledby="customer-list-title">
        <div className="panel-heading list-heading">
          <div>
            <p className="eyebrow">Directory</p>
            <h2 id="customer-list-title">Customers</h2>
          </div>
          <span className="count-badge">{customers.length}</span>
        </div>

        {notice && <p className="alert success" role="status">{notice}</p>}
        {error && <p className="alert error" role="alert">{error}</p>}

        {isLoading ? (
          <p className="loading-state">Loading customers…</p>
        ) : customers.length === 0 ? (
          <div className="empty-state">
            <p className="empty-title">No customers yet</p>
            <p>Create the first customer using the form.</p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Customer</th>
                  <th>Status</th>
                  <th>Created</th>
                  <th><span className="sr-only">Actions</span></th>
                </tr>
              </thead>
              <tbody>
                {customers.map((customer) => (
                  <tr key={customer.id}>
                    <td>
                      <strong>{customer.name}</strong>
                      <span className="cell-detail">{customer.email}</span>
                      <span className="cell-detail mono">{customer.id}</span>
                    </td>
                    <td>
                      <span className={`status ${customer.is_active ? 'active' : 'inactive'}`}>
                        {customer.is_active ? 'Active' : 'Inactive'}
                      </span>
                    </td>
                    <td>{dateFormatter.format(new Date(customer.created_at))}</td>
                    <td>
                      <div className="row-actions">
                        <button
                          className="text-button"
                          type="button"
                          onClick={() => startEditing(customer)}
                        >
                          Edit
                        </button>
                        {customer.is_active && (
                          <button
                            className="text-button danger"
                            type="button"
                            disabled={deactivatingId === customer.id}
                            onClick={() => void handleDeactivate(customer)}
                          >
                            {deactivatingId === customer.id ? 'Deactivating…' : 'Deactivate'}
                          </button>
                        )}
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="panel form-panel" aria-labelledby="customer-form-title">
        <div className="panel-heading">
          <p className="eyebrow">{editingCustomer ? 'Editing customer' : 'New customer'}</p>
          <h2 id="customer-form-title">
            {editingCustomer ? editingCustomer.name : 'Create a customer'}
          </h2>
        </div>

        <form onSubmit={saveCustomer}>
          <label htmlFor="customer-name">Name</label>
          <input
            id="customer-name"
            value={name}
            onChange={(event) => setName(event.target.value)}
            minLength={1}
            maxLength={100}
            autoComplete="name"
            required
          />

          <label htmlFor="customer-email">Email</label>
          <input
            id="customer-email"
            type="email"
            value={email}
            onChange={(event) => setEmail(event.target.value)}
            minLength={3}
            maxLength={254}
            autoComplete="email"
            required
          />

          <div className="form-actions">
            {editingCustomer && (
              <button className="button secondary" type="button" onClick={clearForm}>
                Cancel
              </button>
            )}
            <button className="button primary" type="submit" disabled={isSaving}>
              {isSaving ? 'Saving…' : editingCustomer ? 'Save changes' : 'Create customer'}
            </button>
          </div>
        </form>
      </section>
    </div>
  )
}
