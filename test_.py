from verificaerro import ErrosCriticos

def test_verificar_erro_critico():
    erros = ErrosCriticos()
    assert erros.verificar_erro('500') == 'Erro crítico detectado: 500'
    assert erros.verificar_erro('501') == 'Erro crítico detectado: 501'
    assert erros.verificar_erro('502') == 'Erro crítico detectado: 502'

def test_verificar_erro_nao_critico():
    erros = ErrosCriticos()
    assert erros.verificar_erro('503') == 'Erro não crítico.'
    assert erros.verificar_erro('504') == 'Erro não crítico.'

