from calibre.customize import InterfaceActionBase

class HomepageAPIPlugin(InterfaceActionBase):
    name                = 'Homepage API'
    description         = 'API JSON para estatísticas de leitura'
    supported_platforms = ['windows', 'osx', 'linux']
    author              = 'Helder'
    version             = (1, 0, 5)
    minimum_calibre_version = (5, 0, 0)
    
    # O nome 'homepage_api' vem do arquivo .txt que criamos
    actual_plugin = 'calibre_plugins.homepage_api.action:HomepageAPIAction'