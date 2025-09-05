const express = require('express');
const router = express.Router();

// Import controllers
const userController = require('../controllers/userController');

// API Info
router.get('/', (req, res) => {
  res.json({
    message: 'API v1.0',
    documentation: '/api/docs',
    endpoints: {
      users: '/api/users'
    }
  });
});

// User routes
router.get('/users', userController.getAllUsers);
router.get('/users/:id', userController.getUserById);
router.post('/users', userController.createUser);
router.put('/users/:id', userController.updateUser);
router.delete('/users/:id', userController.deleteUser);

// Example protected route (add authentication middleware as needed)
router.get('/protected', (req, res) => {
  res.json({
    message: 'This is a protected route',
    user: req.user || null
  });
});

module.exports = router;