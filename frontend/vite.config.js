import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
// 前端跑在 5173,把 /api 代理到后端 8100 —— 同源,免 CORS 烦恼。
export default defineConfig({
    plugins: [react()],
    server: {
        port: 5173,
        proxy: {
            "/api": {
                target: "http://localhost:8100",
                changeOrigin: true,
            },
        },
    },
});
