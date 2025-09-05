const express = require('express');
const router = express.Router();

// Home route
router.get('/', (req, res) => {
  res.json({
    message: 'مرحباً بك في {{ project_name }}',
    description: 'Express.js API server',
    version: '1.0.0',
    endpoints: {
      health: '/health',
      api: '/api'
    }
  });
});

// About route
router.get('/about', (req, res) => {
  res.json({
    name: '{{ project_name }}',
    description: 'تطبيق Express.js تم إنشاؤه باستخدام Project Template Generator',
    version: '1.0.0',
    features: [
      'Express.js Framework',
      'Security Middleware',
      'Rate Limiting',
      'CORS Support',
      'Error Handling',
      'Logging',
      'Compression'
    ]
  });
});

module.exports = router;