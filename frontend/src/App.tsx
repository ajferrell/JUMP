import { useState } from 'react'
import './App.css'
import { AccountsPage } from './features/accounts/AccountsPage'
import { CustomersPage } from './features/customers/CustomersPage'
import { TransactionsPage } from './features/transactions/TransactionsPage'

type Feature = 'customers' | 'accounts' | 'transactions'

const featureTitles: Record<Feature, string> = {
  customers: 'Customer management',
  accounts: 'Account management',
  transactions: 'Transaction management',
}

function App() {
  const [activeFeature, setActiveFeature] = useState<Feature>('customers')

  return (
    <div className="app-shell">
      <div className="app-top">
        <header className="app-header">
          <div className="brand-mark" aria-hidden="true">J</div>
          <div>
            <p className="eyebrow">JUMP Bank</p>
            <h1>{featureTitles[activeFeature]}</h1>
          </div>
        </header>

        <nav className="feature-nav" aria-label="Bank features">
          {(['customers', 'accounts', 'transactions'] as const).map((feature) => (
            <button
              className={`nav-button ${activeFeature === feature ? 'selected' : ''}`}
              type="button"
              key={feature}
              onClick={() => setActiveFeature(feature)}
            >
              {feature[0].toUpperCase() + feature.slice(1)}
            </button>
          ))}
        </nav>
      </div>

      <main>
        {activeFeature === 'customers' && <CustomersPage />}
        {activeFeature === 'accounts' && <AccountsPage />}
        {activeFeature === 'transactions' && <TransactionsPage />}
      </main>
    </div>
  )
}

export default App
