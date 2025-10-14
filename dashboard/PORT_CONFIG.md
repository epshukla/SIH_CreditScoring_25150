# Port Configuration

## Current Configuration

- **Backend (Flask)**: Port **5010**
- **Frontend (React)**: Port **3000**

## URLs

- Backend API: `http://localhost:5010`
- API Endpoints: `http://localhost:5010/api/v1/...`
- Health Check: `http://localhost:5010/health`
- Frontend: `http://localhost:3000`

## Files Updated

1. `backend/run.py` - Flask server port set to 5010
2. `frontend/vite.config.js` - Proxy target updated to localhost:5010
3. `start-backend.sh` - Startup message updated

## API Examples

```bash
# Health check
curl http://localhost:5010/health

# Get statistics
curl http://localhost:5010/api/v1/stats

# Get risk segments
curl http://localhost:5010/api/v1/risk-segments

# Get beneficiaries
curl http://localhost:5010/api/v1/beneficiaries?page=1&per_page=20
```

## Changing Ports

### To change backend port:

1. Edit `backend/run.py`:
   ```python
   app.run(host='0.0.0.0', port=YOUR_PORT, debug=True)
   ```

2. Edit `frontend/vite.config.js`:
   ```javascript
   proxy: {
     '/api': {
       target: 'http://localhost:YOUR_PORT',
     }
   }
   ```

3. Update `start-backend.sh` message

### To change frontend port:

Edit `frontend/vite.config.js`:
```javascript
server: {
  port: YOUR_PORT,
  // ...
}
```
