"""Prepara os dois bancos descartáveis do laboratório local."""
from agent.app import preparar_banco as preparar_banco_vulneravel
from agent.app_secure import preparar_banco as preparar_banco_seguro

if __name__ == "__main__":
    preparar_banco_vulneravel()
    preparar_banco_seguro()
    print("Bancos locais de demonstração preparados.")
    print("Use apenas as contas fictícias descritas no README.")
