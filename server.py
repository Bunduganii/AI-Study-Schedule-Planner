import json
from http.server import SimpleHTTPRequestHandler, HTTPServer

class AIPlannerHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/api/schedule':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data)
            
            subjects = data.get('subjects', [])
            total_hours = float(data.get('hours', 1.0))
            
            weights = {'easy': 1.0, 'medium': 2.0, 'hard': 3.0}
            active = [s for s in subjects if not s.get('completed', False)]
            
            # AI Logic: Calculate Priority based on difficulty and urgency
            for s in active:
                s['priority'] = weights.get(s.get('diff', 'medium'), 2.0) / max(1, int(s.get('days', 1)))
            
            # AI Logic: Sort by Priority (Intelligent Decision Making)
            active.sort(key=lambda x: x['priority'], reverse=True)
            total_pri = sum(s['priority'] for s in active)
            
            # AI Logic: Proportional Time Allocation
            for s in active:
                s['allocated_hours'] = (s['priority'] / total_pri) * total_hours if total_pri else 0
                
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'optimized': active}).encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == '__main__':
    port = 8000
    print(f"✅ AI Backend Server running on http://localhost:{port}")
    print("👉 Open that link in your browser to use the App!")
    print("Press Ctrl+C to stop.")
    HTTPServer(('', port), AIPlannerHandler).serve_forever()
