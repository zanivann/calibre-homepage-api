import json
from http.server import BaseHTTPRequestHandler, HTTPServer

def run_server(gui, porta=8099):
    class StatsHandler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == '/api/stats':
                try:
                    db = gui.current_db.new_api
                    book_ids = db.all_book_ids()
                    total_books = len(book_ids)
                    
                    authors = set()
                    for book_id in book_ids:
                        book_authors = db.field_for('authors', book_id)
                        if book_authors:
                            authors.update(book_authors)
                    
                    read_count = 0
                    unread_count = 0
                    
                    # Nome da sua coluna customizada (com o prefixo #)
                    coluna_lido = '#ko_statusbool'
                    
                    for book_id in book_ids:
                        try:
                            # Na new_api, colunas Sim/Não retornam True, False ou None
                            status = db.field_for(coluna_lido, book_id)
                            if status is True: 
                                read_count += 1
                            else:
                                unread_count += 1
                        except:
                            # Caso a coluna falhe por algum motivo, contamos como não lido
                            unread_count += 1

                    data = {
                        "total_livros": total_books,
                        "total_autores": len(authors),
                        "lidos": read_count,
                        "nao_lidos": unread_count
                    }
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(json.dumps(data).encode('utf-8'))

                except Exception as e:
                    self.send_response(500)
                    self.end_headers()
                    self.wfile.write(json.dumps({"error": str(e)}).encode('utf-8'))
            else:
                self.send_response(404)
                self.end_headers()

    try:
        server = HTTPServer(('0.0.0.0', porta), StatsHandler)
        server.serve_forever()
    except Exception as e:
        print(f"Erro fatal: {e}")