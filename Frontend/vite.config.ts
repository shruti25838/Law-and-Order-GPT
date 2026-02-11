import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true
  },
  preview: {
    port: 4173,
    host: true,
    allowedHosts: [
      'legallens-ai-frontend.onrender.com',
      'localhost',
      '127.0.0.1'
    ]
  }
})
