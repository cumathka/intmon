// copy-assets.js
import fs from 'fs'
import path from 'path'

// source ve target file
const sourceDir = path.resolve('dist/assets')
const targetDir = '/Users/cumakaya/Desktop/web/intmon/static/assets' // Django static way

// copyFolderSync f  
function copyFolderSync(from, to) {
  fs.mkdirSync(to, { recursive: true })
  fs.readdirSync(from).forEach((element) => {
    const fromPath = path.join(from, element)
    const toPath = path.join(to, element)
    if (fs.lstatSync(fromPath).isFile()) {
      fs.copyFileSync(fromPath, toPath)
    } else {
      copyFolderSync(fromPath, toPath)
    }
  })
}

if (!fs.existsSync(sourceDir)) {
  console.error(`❌ Source folder not found: ${sourceDir}`)
  process.exit(1)
}

console.log(`📂 ${sourceDir} → ${targetDir} Coppying...`)
copyFolderSync(sourceDir, targetDir)
console.log('✅ Copy completed!')
