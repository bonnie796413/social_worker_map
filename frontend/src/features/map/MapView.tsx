import 'leaflet/dist/leaflet.css'
import * as L from 'leaflet'
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'
import { MapContainer, Marker, Popup, TileLayer } from 'react-leaflet'

// 修正打包後 Leaflet 預設標記圖示遺失的問題
L.Icon.Default.mergeOptions({
  iconRetinaUrl: markerIcon2x,
  iconUrl: markerIcon,
  shadowUrl: markerShadow,
})

// 台灣中心點(約略)
const TAIWAN_CENTER: [number, number] = [23.97, 120.97]

export function MapView() {
  return (
    <MapContainer center={TAIWAN_CENTER} zoom={8} className="map-root">
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> 貢獻者'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      {/* 範例標記:之後改為從後端載入的危險點位 */}
      <Marker position={TAIWAN_CENTER}>
        <Popup>範例標記:危險點位將顯示在這裡。</Popup>
      </Marker>
    </MapContainer>
  )
}
