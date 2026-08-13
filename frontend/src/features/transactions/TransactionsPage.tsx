import { useEffect, useState, type FormEvent } from 'react'
import {
  listTransactions,
  transferFunds,
  type Transaction,
  type TransactionFilters,
} from './transactionApi'

const dateTimeFormatter = new Intl.DateTimeFormat(undefined, {
  dateStyle: 'medium',
  timeStyle: 'short',
})

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : 'Something went wrong.'
}

export function TransactionsPage() {
  const [transactions, setTransactions] = useState<Transaction[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [isTransferring, setIsTransferring] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [notice, setNotice] = useState<string | null>(null)

  const [startDate, setStartDate] = useState('')
  const [typeFilter, setTypeFilter] = useState('')
  const [fromAccountId, setFromAccountId] = useState('')
  const [toAccountId, setToAccountId] = useState('')
  const [amount, setAmount] = useState('')

  useEffect(() => {
    void loadTransactions()
  }, [])

  async function loadTransactions(filters: TransactionFilters = {}) {
    setIsLoading(true)
    setError(null)

    try {
      setTransactions(await listTransactions(filters))
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsLoading(false)
    }
  }

  function applyFilters(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    void loadTransactions({ startDate, type: typeFilter })
  }

  function clearFilters() {
    setStartDate('')
    setTypeFilter('')
    void loadTransactions()
  }

  async function submitTransfer(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setIsTransferring(true)
    setError(null)
    setNotice(null)

    try {
      const transaction = await transferFunds({
        from_account_id: fromAccountId,
        to_account_id: toAccountId,
        amount,
      })

      setTransactions((current) => [...current, transaction])
      setFromAccountId('')
      setToAccountId('')
      setAmount('')
      setNotice(`${transaction.id} completed.`)
    } catch (requestError) {
      setError(errorMessage(requestError))
    } finally {
      setIsTransferring(false)
    }
  }

  return (
    <div className="feature-layout">
      <section className="panel list-panel" aria-labelledby="transaction-list-title">
        <div className="panel-heading list-heading">
          <div>
            <p className="eyebrow">Activity</p>
            <h2 id="transaction-list-title">Transactions</h2>
          </div>
          <span className="count-badge">{transactions.length}</span>
        </div>

        <form className="filter-bar" onSubmit={applyFilters}>
          <input
            aria-label="Starting date"
            type="date"
            value={startDate}
            onChange={(event) => setStartDate(event.target.value)}
          />
          <select
            aria-label="Transaction type"
            value={typeFilter}
            onChange={(event) => setTypeFilter(event.target.value)}
          >
            <option value="">All types</option>
            <option value="TRANSFER">Transfer</option>
          </select>
          <button className="button primary" type="submit">Filter</button>
          <button className="button secondary" type="button" onClick={clearFilters}>Clear</button>
        </form>

        {notice && <p className="alert success" role="status">{notice}</p>}
        {error && <p className="alert error" role="alert">{error}</p>}

        {isLoading ? (
          <p className="loading-state">Loading transactions…</p>
        ) : transactions.length === 0 ? (
          <div className="empty-state">
            <p className="empty-title">No matching transactions</p>
            <p>Submit a transfer or change the filters.</p>
          </div>
        ) : (
          <div className="table-scroll">
            <table>
              <thead>
                <tr>
                  <th>Transaction</th>
                  <th>From</th>
                  <th>To</th>
                  <th>Amount</th>
                  <th>Created</th>
                </tr>
              </thead>
              <tbody>
                {transactions.map((transaction) => (
                  <tr key={transaction.id}>
                    <td>
                      <strong className="mono">{transaction.id}</strong>
                      <span className="cell-detail">{transaction.type}</span>
                    </td>
                    <td className="mono">{transaction.from_account_id}</td>
                    <td className="mono">{transaction.to_account_id}</td>
                    <td className="amount">${transaction.amount}</td>
                    <td>{dateTimeFormatter.format(new Date(transaction.created_at))}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>

      <section className="panel form-panel" aria-labelledby="transfer-form-title">
        <div className="panel-heading">
          <p className="eyebrow">New transaction</p>
          <h2 id="transfer-form-title">Transfer funds</h2>
        </div>

        <form onSubmit={submitTransfer}>
          <label htmlFor="from-account-id">From account</label>
          <input
            id="from-account-id"
            value={fromAccountId}
            onChange={(event) => setFromAccountId(event.target.value)}
            placeholder="ACCT-…"
            required
          />

          <label htmlFor="to-account-id">To account</label>
          <input
            id="to-account-id"
            value={toAccountId}
            onChange={(event) => setToAccountId(event.target.value)}
            placeholder="ACCT-…"
            required
          />

          <label htmlFor="transfer-amount">Amount</label>
          <input
            id="transfer-amount"
            type="number"
            min="0.01"
            step="0.01"
            value={amount}
            onChange={(event) => setAmount(event.target.value)}
            required
          />

          <div className="form-actions">
            <button className="button primary" type="submit" disabled={isTransferring}>
              {isTransferring ? 'Transferring…' : 'Transfer funds'}
            </button>
          </div>
        </form>
      </section>
    </div>
  )
}
