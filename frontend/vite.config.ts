import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
import { VitePWA } from 'vite-plugin-pwa'

// https://vite.dev/config/
export default defineConfig({
  server: {
    port: 8081,
    strictPort: true,
  },
  plugins: [
    react(),
    VitePWA({
      registerType: 'autoUpdate',
      manifest: {
        name: '社工危險地圖',
        short_name: '危險地圖',
        description: '社工師之間分享的危險點位與找路地圖',
        theme_color: '#b91c1c',
        background_color: '#ffffff',
        display: 'standalone',
        lang: 'zh-Hant',
        // TODO: 設計圖示後補上 icons
        icons: [],
      },
    }),
  ],
})
