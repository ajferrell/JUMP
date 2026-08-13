import './App.css'
import { CustomersPage } from './features/customers/CustomersPage'

function App() {
  return (
    <div className="app-shell">
      <header className="app-header">
        <div className="brand-mark" aria-hidden="true">
          J
        </div>
        <div>
          <p className="eyebrow">JUMP Bank</p>
          <h1>Customer management</h1>
        </div>
      </header>

      <main>
        <CustomersPage />
      </main>
    </div>
  )
}

export default App
