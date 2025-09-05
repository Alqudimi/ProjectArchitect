const request = require('supertest');
const app = require('../app');

describe('API Routes', () => {
  describe('GET /api', () => {
    it('should return API information', async () => {
      const res = await request(app)
        .get('/api')
        .expect(200);
      
      expect(res.body).toHaveProperty('message', 'API v1.0');
      expect(res.body).toHaveProperty('endpoints');
    });
  });

  describe('User API', () => {
    describe('GET /api/users', () => {
      it('should return list of users', async () => {
        const res = await request(app)
          .get('/api/users')
          .expect(200);
        
        expect(res.body).toHaveProperty('success', true);
        expect(res.body).toHaveProperty('data');
        expect(Array.isArray(res.body.data)).toBe(true);
        expect(res.body).toHaveProperty('pagination');
      });

      it('should support pagination', async () => {
        const res = await request(app)
          .get('/api/users?page=1&limit=2')
          .expect(200);
        
        expect(res.body.pagination).toHaveProperty('current', 1);
        expect(res.body.data.length).toBeLessThanOrEqual(2);
      });
    });

    describe('GET /api/users/:id', () => {
      it('should return user by ID', async () => {
        const res = await request(app)
          .get('/api/users/1')
          .expect(200);
        
        expect(res.body).toHaveProperty('success', true);
        expect(res.body.data).toHaveProperty('id', 1);
      });

      it('should return 404 for non-existent user', async () => {
        const res = await request(app)
          .get('/api/users/999')
          .expect(404);
        
        expect(res.body).toHaveProperty('success', false);
        expect(res.body.message).toContain('غير موجود');
      });
    });

    describe('POST /api/users', () => {
      it('should create new user', async () => {
        const newUser = {
          name: 'مستخدم جديد',
          email: 'newuser@example.com'
        };

        const res = await request(app)
          .post('/api/users')
          .send(newUser)
          .expect(201);
        
        expect(res.body).toHaveProperty('success', true);
        expect(res.body.data).toHaveProperty('name', newUser.name);
        expect(res.body.data).toHaveProperty('email', newUser.email);
      });

      it('should return 400 for missing required fields', async () => {
        const res = await request(app)
          .post('/api/users')
          .send({})
          .expect(400);
        
        expect(res.body).toHaveProperty('success', false);
        expect(res.body.message).toContain('مطلوبان');
      });
    });

    describe('PUT /api/users/:id', () => {
      it('should update existing user', async () => {
        const updatedUser = {
          name: 'اسم محدث',
          email: 'updated@example.com'
        };

        const res = await request(app)
          .put('/api/users/1')
          .send(updatedUser)
          .expect(200);
        
        expect(res.body).toHaveProperty('success', true);
        expect(res.body.data).toHaveProperty('name', updatedUser.name);
      });

      it('should return 404 for non-existent user', async () => {
        const res = await request(app)
          .put('/api/users/999')
          .send({ name: 'Test', email: 'test@example.com' })
          .expect(404);
        
        expect(res.body).toHaveProperty('success', false);
      });
    });

    describe('DELETE /api/users/:id', () => {
      it('should delete existing user', async () => {
        const res = await request(app)
          .delete('/api/users/1')
          .expect(200);
        
        expect(res.body).toHaveProperty('success', true);
        expect(res.body.message).toContain('تم حذف');
      });

      it('should return 404 for non-existent user', async () => {
        const res = await request(app)
          .delete('/api/users/999')
          .expect(404);
        
        expect(res.body).toHaveProperty('success', false);
      });
    });
  });
});