import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

export default defineConfig({
  base: '/static/', // STATIC_URL ile aynı
  build: {
    outDir: 'dist',        // default zaten 'dist'
    assetsDir: 'assets'    // CSS/JS assets klasörü
  },
  plugins: [
    vue(),
    vueDevTools(),
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    },
  },
  optimizeDeps: {
    include: ['object-assign']
  }
})
