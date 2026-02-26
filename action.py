from calibre.gui2.actions import InterfaceAction
from threading import Thread
# Importação usando o namespace oficial que o arquivo .txt habilita
from calibre_plugins.homepage_api.server import run_server

class HomepageAPIAction(InterfaceAction):
    name = 'Homepage API'
    action_spec = ('Homepage API', None, 'Inicia API', None)
    
    def genesis(self):
        self.server_thread = Thread(target=run_server, args=(self.gui,), daemon=True)
        self.server_thread.start()