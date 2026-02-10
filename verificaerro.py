class ErrosCriticos:

    def __init__ (self):
        self.erros = "500", "501", "502"

    def verificar_erro(self, codigo_erro = str):
        if codigo_erro in self.erros:
            return f'Erro crítico detectado: {codigo_erro}'
        else:
            return 'Erro não crítico.'

# Criando um objeto da classe
erros = ErrosCriticos()

# Testando os códigos

print(erros.verificar_erro('500'))
print(erros.verificar_erro('501'))
print(erros.verificar_erro('502'))
print(erros.verificar_erro('503'))
print(erros.verificar_erro('504'))