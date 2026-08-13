import { useEffect, useState, type FormEvent } from 'react'
import {
  createAccount,
  listAccounts,
  type Account,
  type AccountFilters,
} from './accountApi'

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : 'Something went wrong.'
}

export function AccountsPage() {
  const [accounts, setAccounts] = useState<Account[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [isSaving, setIsSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [notice, setNotice] = useState<string | null>(null)

  const [branchFilter, setBranchFilter] = useState('')
  const [balanceFilter, setBalanceFilter] = useState('')
  const [customerId, setCustomerId] = useState('')
  const [branchId, setBranchId] = useState('')
  const [openingBalance, setOpeningBalance] = useState('0.00')

  useEffect(() => {
    void loadAccounts()
  }, [])

  async function loadAccounts(filters: AccountFilters = {}) {
    setIsLoading(true)
    setError(null)

    try {
      setAccounts(await listAccounts(filters))
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsLoading(false)
    }
  }

  function applyFilters(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    void loadAccounts({ branchId: branchFilter, minBalance: balanceFilter })
  }

  function clearFilters() {
    setBranchFilter('')
    setBalanceFilter('')
    void loadAccounts()
  }

  async function saveAccount(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setIsSaving(true)
    setError(null)
    setNotice(null)

    try {
      const account = await createAccount({
        customer_id: customerId,
        branch_id: branchId,
        opening_balance: openingBalance,
      })

      setAccounts((current) => [...current, account])
      setCustomerId('')
      setBranchId('')
      setOpeningBalance('0.00')
      setNotice(`${account.id} was created.`)
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsSaving(false)
    }
  }

  return (
    <div className="feature-layout">
      <section className="panel list-panel" aria-labelledby="account-list-title">
        <div className="panel-heading list-heading">
          <div>
            <p className="eyebrow">Ledger</p>
            <h2 id="account-list-title">Accounts</h2>
          </div>
          <span className="count-badge">{accounts.length}</span>
        </div>

        <form className="filter-bar" onSubmit={applyFilters}>
          <input
            aria-label="Filter by branch ID"
            placeholder="Branch ID"
            value={branchFilter}
            onChange={(event) => setBranchFilter(event.target.value)}
          />
          <input
            aria-label="Minimum balance"
            placeholder="Minimum balance"
            type="number"
            min="0"
            step="0.01"
            value={balanceFilter}
            onChange={(event) => setBalanceFilter(event.target.value)}
          />
          <button className="button primary" type="submit">Filter</button>
          <button className="button secondary" type="button" onClick={clearFilters}>Clear</button>
        </form>

        {notice && <p className="alert success" role="status">{notice}</p>}
        {error && <p className="alert error" role="alert">{error}</p>}

        {isLoading ? (
          <p className="loading-state">Loading accounts…</p>
        ) : accounts.length === 0 ? (
          <div className="empty-state">
            <p className="empty-title">No matching accounts</p>
            <p>Create an account or change the filters.</p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Account</th>
                  <th>Customer</th>
                  <th>Branch</th>
                  <th>Balance</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {accounts.map((account) => (
                  <tr key={account.id}>
                    <td><strong className="mono">{account.id}</strong></td>
                    <td className="mono">{account.customer_id}</td>
                    <td>{account.branch_id}</td>
                    <td className="amount">${account.balance}</td>
                    <td>
                      <span className={`status ${account.is_active ? 'active' : 'inactive'}`}>
                        {account.is_active ? 'Active' : 'Inactive'}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="panel form-panel" aria-labelledby="account-form-title">
        <div className="panel-heading">
          <p className="eyebrow">New account</p>
          <h2 id="account-form-title">Open an account</h2>
        </div>

        <form onSubmit={saveAccount}>
          <label htmlFor="account-customer-id">Customer ID</label>
          <input
            id="account-customer-id"
            value={customerId}
            onChange={(event) => setCustomerId(event.target.value)}
            placeholder="CUST-…"
            required
          />

          <label htmlFor="account-branch-id">Branch ID</label>
          <input
            id="account-branch-id"
            value={branchId}
            onChange={(event) => setBranchId(event.target.value)}
            placeholder="BRANCH-001"
            required
          />

          <label htmlFor="opening-balance">Opening balance</label>
          <input
            id="opening-balance"
            type="number"
            min="0"
            step="0.01"
            value={openingBalance}
            onChange={(event) => setOpeningBalance(event.target.value)}
            required
          />

          <div className="form-actions">
            <button className="button primary" type="submit" disabled={isSaving}>
              {isSaving ? 'Opening…' : 'Open account'}
            </button>
          </div>
        </form>
      </section>
    </div>
  )
}
