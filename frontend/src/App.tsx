import { MapView } from './features/map/MapView'
import './App.css'

function App() {
  return (
    <div className="app">
      <header className="app__header">社工危險地圖</header>
      <main className="app__main">
        <MapView />
      </main>
    </div>
  )
}

export default App
