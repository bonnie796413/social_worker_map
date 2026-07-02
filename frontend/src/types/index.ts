// 危險類型(對應後端 domain 的 DangerType)
export type DangerType =
  | 'harm_others' // 傷人
  | 'self_harm' // 自殘
  | 'sexual_harassment' // 性騷擾
  | 'verbal_threat' // 言語威脅
  | 'weapon' // 武器
  | 'dangerous_animal' // 危險動物
  | 'substance' // 毒品 / 酒精
  | 'environment' // 環境危險

// 危險點位
export interface DangerPoint {
  id: string
  latitude: number
  longitude: number
  dangerRating: number // 1~5 顆星
  dangerTypes: DangerType[]
  note?: string
}
