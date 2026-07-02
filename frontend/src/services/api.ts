// 後端 API 基礎位址;可用環境變數 VITE_API_BASE 覆寫
const API_BASE = import.meta.env.VITE_API_BASE ?? 'http://localhost:8000/api'

export interface PingResponse {
  status: string
  service: string
}

// 健康檢查:確認前端能連到後端
export async function ping(): Promise<PingResponse> {
  const res = await fetch(`${API_BASE}/ping/`)
  if (!res.ok) {
    throw new Error(`API 錯誤:${res.status}`)
  }
  return res.json()
}
