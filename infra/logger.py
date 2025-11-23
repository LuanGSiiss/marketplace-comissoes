import datetime

class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance.historico = []
        return cls._instance

    def log(self, mensagem):
        data = datetime.datetime.now().strftime("%H:%M:%S")
        texto = f"[{data}] {mensagem}"
        self.historico.append(texto)
        print(f"LOG: {texto}")

    def get_logs(self):
        return self.historico