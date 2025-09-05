const { defineConfig } = require('@vue/cli-service')
module.exports = defineConfig({
  transpileDependencies: true,
  
  // Development server configuration
  devServer: {
    port: 8080,
    open: true,
    hot: true
  },
  
  // Build configuration
  outputDir: 'dist',
  assetsDir: 'static',
  
  // CSS configuration
  css: {
    extract: process.env.NODE_ENV === 'production',
    sourceMap: false
  }
})