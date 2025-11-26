import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vitejs.dev/config/
export default defineConfig({
    plugins: [vue()],
    server: {
        port: 5173,
        strictPort: true, // This ensures it won't switch to 5174 if 5173 is busy
    }
})
