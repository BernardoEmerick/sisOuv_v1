from datetime import datetime, date

PRAZO_MINIMO_REITERACAO = 5

def enviar_email(emails, copias, assunto, corpo, anexos=None):
  pass

def formata_texto(textoOriginal):
    excecoes = ['de', 'da', 'do', 'das', 'dos', 'e', 'é', 'com', 'em', 'para', 'ou', 'o', 'a', 'os', 'as', 'um', 'uns', 'uma', 'umas', 'von']
    lista_palavras = textoOriginal.strip().lower().split()
    lista_formatada = []
    for i in range(lista_palavras):
      if i == 0:
        lista_formatada.append(lista_palavras[i].title())
      else:
        if lista_palavras[i] in excecoes:
          lista_formatada.append(lista_palavras[i])
        else:
          lista_formatada.append(lista_palavras[i].title())
      return ' '.join(lista_formatada)

class Endereco:
    def __init__(
        self,
        tipo_logradouro: str = "Rua",
        logradouro: str = None,
        numero: str = None,
        complemento: str = None,
        cep: str = None,
        bairro: str = None,
        municipio: str = None,
        estado: str = None,
    ):
        self._tipo_logradouro = tipo_logradouro
        self._logradouro = logradouro
        self._numero = numero
        self._complemento = complemento
        self._cep = cep
        self._bairro = bairro
        self._municipio = municipio
        self._estado = estado

    @property
    def tipo_logradouro(self):
        return self._tipo_logradouro

    @tipo_logradouro.setter
    def tipo_logradouro(self, novo):
        self._tipo_logradouro = novo

    @tipo_logradouro.deleter
    def tipo_logradouro(self):
        del self._tipo_logradouro

    @property
    def logradouro(self):
        return self._logradouro

    @logradouro.setter
    def logradouro(self, novo):
        self._logradouro = novo

    @logradouro.deleter
    def logradouro(self):
        del self._logradouro

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, novo):
        self._numero = novo

    @numero.deleter
    def numero(self):
        del self._numero

    @property
    def complemento(self):
        return self._complemento

    @complemento.setter
    def complemento(self, novo):
        self._complemento = novo

    @complemento.deleter
    def complemento(self):
        del self._complemento

    @property
    def cep(self):
        return self._cep

    @cep.setter
    def cep(self, novo):
        self._cep = novo

    @cep.deleter
    def cep(self):
        del self._cep

    @property
    def bairro(self):
        return self._bairro

    @bairro.setter
    def bairro(self, novo):
        self._bairro = novo

    @bairro.deleter
    def bairro(self):
        del self._bairro

    @property
    def municipio(self):
        return self._municipio

    @municipio.setter
    def municipio(self, novo):
        self._municipio = novo

    @municipio.deleter
    def municipio(self):
        del self._municipio

    @property
    def estado(self):
        return self._estado

    @estado.setter
    def estado(self, novo):
        self._estado = novo

    @estado.deleter
    def estado(self):
        del self._estado

class Demandante:
    def __init__(
        self,
        nome: str,
        email: str = None,
        telefone: str = None,
        endereco: 'Endereco' = None
    ):
        self._nome = nome
        self._email = email
        self._telefone = telefone
        self._endereco = endereco

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, novo):
        self._email = novo

    @email.deleter
    def email(self):
        del self._email

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, novo):
        self._telefone = novo

    @telefone.deleter
    def telefone(self):
        del self._telefone

    @property
    def endereco(self):
        return self._endereco

    @endereco.setter
    def endereco(self, novo):
        self._endereco = novo

    @endereco.deleter
    def endereco(self):
        del self._endereco
  
    def vocativo(self):
      return self.nome

class PessoaFisica(Demandante):
    def __init__(
        self,
        nome: str,
        cpf: str,
        email: str = None,
        telefone: str = None,
        endereco: 'Endereco' = None,
        sexo: str = None,
        ocupacao: str = None,
        escolaridade: str = None,
        data_nascimento: date = None
    ):
        super().__init__(nome, email, telefone, endereco)
        self._cpf = cpf
        self._sexo = sexo
        self._ocupacao = ocupacao
        self._escolaridade = escolaridade
        self._data_nascimento = data_nascimento

    @property
    def cpf(self):
        return self._cpf

    @cpf.setter
    def cpf(self, novo):
        self._cpf = novo

    @cpf.deleter
    def cpf(self):
        del self._cpf

    @property
    def sexo(self):
        return self._sexo

    @sexo.setter
    def sexo(self, novo):
        self._sexo = novo

    @sexo.deleter
    def sexo(self):
        del self._sexo

    @property
    def ocupacao(self):
        return self._ocupacao

    @ocupacao.setter
    def ocupacao(self, novo):
        self._ocupacao = novo

    @ocupacao.deleter
    def ocupacao(self):
        del self._ocupacao

    @property
    def escolaridade(self):
        return self._escolaridade

    @escolaridade.setter
    def escolaridade(self, novo):
        self._escolaridade = novo

    @escolaridade.deleter
    def escolaridade(self):
        del self._escolaridade

    @property
    def data_nascimento(self):
        return self._data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, novo):
        self._data_nascimento = novo

    @data_nascimento.deleter
    def data_nascimento(self):
        del self._data_nascimento

  
    def vocativo(self):
      if self.sexo:
        if self.sexo.lower() == 'm' or self.sexo.lower() == 'masculino':
          if self.ocupacao.lower() == 'advogado':
            return 'Senhor advogado ' + formata_texto(self.nome) + ','
          return 'Senhor ' + formata_texto(self.nome) + ','
        if self.ocupacao.lower() == 'advogado':
            return 'Senhora advogada ' + formata_texto(self.nome) + ','
          return 'Senhora ' + formata_texto(self.nome) + ','
      if self.ocupacao.lower() == 'advogado':
            return 'Senhor(a) advogado(a) ' + formata_texto(self.nome) + ','
          return 'Senhor(a) ' + formata_texto(self.nome) + ','

class PessoaJuridica(Demandante):
    def __init__(
        self,
        nome: str,
        cnpj: str,
        email: str = None,
        telefone: str = None,
        endereco: 'Endereco' = None,
        tipo_instituicao: str = None,
        area_atuacao: str = None,
        representante: str = None,
        sexo_representante: str = None,
        cargo: str = None,
        cpf_representante: str = None
    ):
        super().__init__(nome, email, telefone, endereco)
        self._cnpj = cnpj
        self._tipo_instituicao = tipo_instituicao
        self._area_atuacao = area_atuacao
        self._representante = representante
        self._sexo_representante = sexo_representante
        self._cargo = cargo
        self._cpf_representante = cpf_representante

    @property
    def cnpj(self):
        return self._cnpj

    @cnpj.setter
    def cnpj(self, novo):
        self._cnpj = novo

    @cnpj.deleter
    def cnpj(self):
        del self._cnpj

    @property
    def tipo_instituicao(self):
        return self._tipo_instituicao

    @tipo_instituicao.setter
    def tipo_instituicao(self, novo):
        self._tipo_instituicao = novo

    @tipo_instituicao.deleter
    def tipo_instituicao(self):
        del self._tipo_instituicao

    @property
    def area_atuacao(self):
        return self._area_atuacao

    @area_atuacao.setter
    def area_atuacao(self, novo):
        self._area_atuacao = novo

    @area_atuacao.deleter
    def area_atuacao(self):
        del self._area_atuacao

    @property
    def representante(self):
        return self._representante

    @representante.setter
    def representante(self, novo):
        self._representante = novo

    @representante.deleter
    def representante(self):
        del self._representante

    @property
    def sexo_representante(self):
        return self._sexo_representante

    @sexo_representante.setter
    def sexo_representante(self, novo):
        self._sexo_representante = novo

    @sexo_representante.deleter
    def sexo_representante(self):
        del self._sexo_representante

    @property
    def cargo(self):
        return self._cargo

    @cargo.setter
    def cargo(self, novo):
        self._cargo = novo

    @cargo.deleter
    def cargo(self):
        del self._cargo

    @property
    def cpf_representante(self):
        return self._cpf_representante

    @cpf_representante.setter
    def cpf_representante(self, novo):
        self._cpf_representante = novo

    @cpf_representante.deleter
    def cpf_representante(self):
        del self._cpf_representante

  
    def vocativo(self):
      if self.representante:
        if self.sexo_representante:
          if self.sexo_representante.lower() == 'm' or self.sexo_representante.lower() == 'masculino':
            return 'Senhor ' + formata_texto(self.representante) + ','
          return 'Senhora ' + formata_texto(self.representante) + ','
        return 'Senhor(a) ' + formata_texto(self.representante) + ','
      return  formata_texto(self.nome) + ','
  

class TipoOuvidoria:
    def __init__(self, nome: str, sigla: str = None):
        self._nome = nome
        self._sigla = sigla

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def sigla(self):
        return self._sigla

    @sigla.setter
    def sigla(self, novo):
        self._sigla = novo

    @sigla.deleter
    def sigla(self):
        del self._sigla


class TipoDemanda:
    def __init__(
        self,
        nome: str,
        prazo: int,
        prazo_ds: int,
        prazo_prorrogado: int,
        prazo_prorrogado_ds: int
    ):
        self._nome = nome
        self._prazo = prazo
        self._prazo_ds = prazo_ds
        self._prazo_prorrogado = prazo_prorrogado
        self._prazo_prorrogado_ds = prazo_prorrogado_ds

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def prazo(self):
        return self._prazo

    @prazo.setter
    def prazo(self, novo):
        self._prazo = novo

    @prazo.deleter
    def prazo(self):
        del self._prazo

    @property
    def prazo_ds(self):
        return self._prazo_ds

    @prazo_ds.setter
    def prazo_ds(self, novo):
        self._prazo_ds = novo

    @prazo_ds.deleter
    def prazo_ds(self):
        del self._prazo_ds

    @property
    def prazo_prorrogado(self):
        return self._prazo_prorrogado

    @prazo_prorrogado.setter
    def prazo_prorrogado(self, novo):
        self._prazo_prorrogado = novo

    @prazo_prorrogado.deleter
    def prazo_prorrogado(self):
        del self._prazo_prorrogado

    @property
    def prazo_prorrogado_ds(self):
        return self._prazo_prorrogado_ds

    @prazo_prorrogado_ds.setter
    def prazo_prorrogado_ds(self, novo):
        self._prazo_prorrogado_ds = novo

    @prazo_prorrogado_ds.deleter
    def prazo_prorrogado_ds(self):
        del self._prazo_prorrogado_ds


    def get_prazos(self):
      prazos = {
        'prazo': self.prazo,
        'prazo_ds': self.prazo_ds,
        'prazo_prorrogado': self.prazo_prorrogado,
        'prazo_prorrogado_ds': self.prazo_prorrogado_ds
      }
      return prazos

class Assunto:
    def __init__(self, nome: str, pai: 'Assunto' = None, descricao: str = None):
        self._nome = nome
        self._pai = pai
        self._descricao = descricao

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def pai(self):
        return self._pai

    @pai.setter
    def pai(self, novo):
        self._pai = novo

    @pai.deleter
    def pai(self):
        del self._pai

    @property
    def descricao(self):
        return self._descricao

    @descricao.setter
    def descricao(self, novo):
        self._descricao = novo

    @descricao.deleter
    def descricao(self):
        del self._descricao

class MotivoEsclarecimento:
    def __init__(self, nome: str, descricao: str = None, texto: str = None):
        self._nome = nome
        self._descricao = descricao
        self._texto = texto

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def descricao(self):
        return self._descricao

    @descricao.setter
    def descricao(self, novo):
        self._descricao = novo

    @descricao.deleter
    def descricao(self):
        del self._descricao

    @property
    def texto(self):
        return self._texto

    @texto.setter
    def texto(self, novo):
        self._texto = novo

    @texto.deleter
    def texto(self):
        del self._texto


class Autoridade:
    def __init__(
        self,
        nome: str,
        sexo: str = None,
        cargo: str = None,
        email: str = None,
        telefone: str = None
    ):
        self._nome = nome
        self._sexo = sexo
        self._cargo = cargo
        self._email = email
        self._telefone = telefone

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def sexo(self):
        return self._sexo

    @sexo.setter
    def sexo(self, novo):
        self._sexo = novo

    @sexo.deleter
    def sexo(self):
        del self._sexo

    @property
    def cargo(self):
        return self._cargo

    @cargo.setter
    def cargo(self, novo):
        self._cargo = novo

    @cargo.deleter
    def cargo(self):
        del self._cargo

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, novo):
        self._email = novo

    @email.deleter
    def email(self):
        del self._email

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, novo):
        self._telefone = novo

    @telefone.deleter
    def telefone(self):
        del self._telefone


class Setor:
    def __init__(
        self,
        nome: str,
        sigla: str = None,
        email: str = None,
        telefone: str = None,
        pai: 'Setor' = None,
        autoridade: 'Autoridade' = None,
        emails_cc: list = None
    ):
        self._nome = nome
        self._sigla = sigla
        self._email = email
        self._telefone = telefone
        self._pai = pai
        self._autoridade = autoridade
        self._emails_cc = emails_cc if emails_cc is not None else []

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, novo):
        self._nome = novo

    @nome.deleter
    def nome(self):
        del self._nome

    @property
    def sigla(self):
        return self._sigla

    @sigla.setter
    def sigla(self, novo):
        self._sigla = novo

    @sigla.deleter
    def sigla(self):
        del self._sigla

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, novo):
        self._email = novo

    @email.deleter
    def email(self):
        del self._email

    @property
    def telefone(self):
        return self._telefone

    @telefone.setter
    def telefone(self, novo):
        self._telefone = novo

    @telefone.deleter
    def telefone(self):
        del self._telefone

    @property
    def pai(self):
        return self._pai

    @pai.setter
    def pai(self, novo):
        self._pai = novo

    @pai.deleter
    def pai(self):
        del self._pai

    @property
    def autoridade(self):
        return self._autoridade

    @autoridade.setter
    def autoridade(self, novo):
        self._autoridade = novo

    @autoridade.deleter
    def autoridade(self):
        del self._autoridade

    @property
    def emails_cc(self):
        return self._emails_cc

    @emails_cc.setter
    def emails_cc(self, novo):
        self._emails_cc = novo

    @emails_cc.deleter
    def emails_cc(self):
        del self._emails_cc


class ClassificacaoObjeto:
    def __init__(
        self,
        tipo_ouvidoria: 'TipoOuvidoria',
        tipo_demanda: 'TipoDemanda',
        assunto: 'Assunto',
        categoria: str,
        setor: 'Setor' = None
    ):
        self._tipo_ouvidoria = tipo_ouvidoria
        self._tipo_demanda = tipo_demanda
        self._assunto = assunto
        self._categoria = categoria
        self._setor = setor

    @property
    def tipo_ouvidoria(self):
        return self._tipo_ouvidoria

    @tipo_ouvidoria.setter
    def tipo_ouvidoria(self, novo):
        self._tipo_ouvidoria = novo

    @tipo_ouvidoria.deleter
    def tipo_ouvidoria(self):
        del self._tipo_ouvidoria

    @property
    def tipo_demanda(self):
        return self._tipo_demanda

    @tipo_demanda.setter
    def tipo_demanda(self, novo):
        self._tipo_demanda = novo

    @tipo_demanda.deleter
    def tipo_demanda(self):
        del self._tipo_demanda

    @property
    def assunto(self):
        return self._assunto

    @assunto.setter
    def assunto(self, novo):
        self._assunto = novo

    @assunto.deleter
    def assunto(self):
        del self._assunto

    @property
    def categoria(self):
        return self._categoria

    @categoria.setter
    def categoria(self, novo):
        self._categoria = novo

    @categoria.deleter
    def categoria(self):
        del self._categoria

    @property
    def setor(self):
        return self._setor

    @setor.setter
    def setor(self, novo):
        self._setor = novo

    @setor.deleter
    def setor(self):
        del self._setor

    def get_prazos(self):
      return self.tipo_demanda.get_prazos()


class Manifestacao:
    def __init__(
        self,
        protocolo: str,
        demandante: 'Demandante',
        classificacao_objeto: 'ClassificacaoObjeto',
        relato: str,
        data_entrada: datetime = None,
        status: bool = True
    ):
        self._protocolo = protocolo
        self._demandante = demandante
        self._classificacao_objeto = classificacao_objeto
        self._relato = relato
        self._data_entrada = data_entrada if data_entrada is not None else datetime.now()
        self._status = status

    @property
    def protocolo(self):
        return self._protocolo

    @protocolo.setter
    def protocolo(self, novo):
        self._protocolo = novo

    @protocolo.deleter
    def protocolo(self):
        del self._protocolo

    @property
    def demandante(self):
        return self._demandante

    @demandante.setter
    def demandante(self, novo):
        self._demandante = novo

    @demandante.deleter
    def demandante(self):
        del self._demandante

    @property
    def classificacao_objeto(self):
        return self._classificacao_objeto

    @classificacao_objeto.setter
    def classificacao_objeto(self, novo):
        self._classificacao_objeto = novo

    @classificacao_objeto.deleter
    def classificacao_objeto(self):
        del self._classificacao_objeto

    @property
    def relato(self):
        return self._relato

    @relato.setter
    def relato(self, novo):
        self._relato = novo

    @relato.deleter
    def relato(self):
        del self._relato

    @property
    def data_entrada(self):
        return self._data_entrada

    @data_entrada.setter
    def data_entrada(self, novo):
        self._data_entrada = novo

    @data_entrada.deleter
    def data_entrada(self):
        del self._data_entrada

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, novo):
        self._status = novo

    @status.deleter
    def status(self):
        del self._status

    @property
    def email_demandante(self) -> str | None:
      return self._demandante.email if self._demandante is not None else None
    
    @email_demandante.setter
    def email_demandante(self, novo: str) -> None:
        if self._demandante is None:
            raise AttributeErro('Não é possível definir email sem um demandante.')
        self._demandante.mail = novo

    @email_demandante.deleter
    def email_demandante(self) -> None:
        if self._demandante is not None:
            del self._demandante.email
      
      
    def vocativo(self):
      return self._demandante.vocativo() if self._demandante is not None else None
  
    def assunto(self):
      return self._classificacao_objeto.assunto
  
    def categoria(self):
      return self._classificacao_objeto.categoria
  
    def tipo_demanda(self):
      return self._classificacao_objeto.tipo_demanda
  
    def tipo_ouvidoria(self):
      return self._classificacao_objeto.tipo_ouvidoria
  
    def get_prazos(self):
      return self._classificacao_objeto.get_prazos()

class Demanda:
  protocolo: str = None
  sequencial: int = 1
  manifestacao: Manifestacao
  classificacao_objeto: ClassificacaoObjeto = None
  quantidade: int = 1
  data_inicio: datetime = None
  data_resposta: datetime = None
  resposta: str = None
  status: bool = True
  esclarecimento_demandante: bool = False
  direcionada: bool = False

  def email_demandante(self):
    return self.manifestacao.email_demandante()

  def vocativo(self):
    return self.manifestacao.vocativo()

  def assunto(self):
    return self.manifestacao.assunto()

  def categoria(self):
    return self.manifestacao.categoria()

  def tipo_demanda(self):
    return self.manifestacao.tipo_demanda()

  def tipo_ouvidoria(self):
    return self.manifestacao.tipo_ouvidoria()

  def esclarecimento_demandante(self):
    self.esclarecimento_demandante = True

  def direcionar(self):
    self.direcionada = True

  def get_prazos(self):
    return self._manifestacao.get_prazos()

class EsclarecimentoDemandante:
  demanda: Demanda
  data_envio: datetime = datetime.now()
  pedido: str = None
  retorno: str = None
  data_retorno: datetime = None
  motivos: list = []
  prazo: int = 10

  def protocolo_demanda(self):
    return self.demanda.protocolo

  def email_demandante(self):
    return self.demanda.email_demandante()

  def vocativo(self):
    return self.demanda.vocativo()
  
  def envia_esclarecimentos(self):
    corpo = ''
    for motivo in self.motivos:
      vocativo = self.vocativo()
      corpo = 'Esta é a introdução do pedido de esclarecimentos./n'
      corpo += '/n'.join(motivo.texto)
      corpo += f'/nEste pedido de esclarecimentos deve ser respondidos em {self.prazo} dias. Caso contrário, será dada como encerrada.'
      corpo += f'/nAtenciosamente,'
      body = vocativo + '/n' + corpo
      assunto = f'{self.protocolo_demanda()} - Esclarecimentos'
      envia_email([self.demanda.vocativo()], [], assunto, body)
      self.demanda.esclarecimento_demandante()
      
      
class Direcionamento:
  demanda: Demanda
  pai: Direcionamento = None
  data_envio: datetime = datetime.now()
  data_retorno: datetime = None
  setor: Setor = None
  email_to: list = []
  email_cc: list = []
  email_assunto: str = None
  email_body: str = None
  retorno: str = None
  status: bool = True
  prorrogado: bool = False
  no_prazo: bool = True
  aguarda_analise: bool = False
  ultima_reiteracao: date = None
  prazo_minimo_reiteracao: int = PRAZO_MINIMO_REITERACAO


  @property
  def no_prazo(self):
    return self._no_prazo

  @no_prazo.setter
  def no_prazo(self):
    tempo = datetime.today() - self.data_envio.date
    prazos = self.get_prazos()
    if self.prorrogado:
      prazo = prazos['prazo_ds']
    else:
      prazo = prazos['prazo_prorrogado_ds']
    if tempo > prazo:
      self._no_prazo = False

  def get_prazos(self):
    return self.demanda.get_prazos()

  def reiterar(self):
    tempo = datetime.today() - self.data_envio.date
    if self.status and tempo >= self.prazo_minimo_reiteracao:
      self.no_prazo()
      if tempo > self.no_prazo:
        situacao = 'Fora do prazo'
      else:
        situacao = 'No prazo'
      texto = 'MENSAGEM AUTOMÁTICA - RESPONDA NO EMAIL ORIGINAL DO DIRECIONAMENTO/n/n'
      texto += f'Protocolo: {self.demanda.protocolo}/n'
      texto += f'Data envio: {self.data_envio}'/n
      texto += f'Tempo: {tempo}/n'
      texto += f'Situação: {situacao}/n'
      if not self.no_prazo:
        texto += f'Solicitamos o envio da resposta ao email original do direcionamento no prazo de três dias./nA confiança do cidadão nos serviços prestados requer que os compromissos legais ou os assumidos pela administração pública sejam cumpridos./n'
      if self.demanda.tipo_ouvidoria().lower() == 'mulher':
        texto += f'Atenciosamente,/nOuvidoria da Mulher do Poder Judiciário de Santa Catarina'
      else:
        texto += f'Atenciosamente,/nOuvidoria do Poder Judiciário de Santa Catarina'
      enviar_email(self.email_to, self.email_cc, self.email_assunto, texto)
  
  def responder(self, texto, data):
    self.data_retorno(data)
    self.retorno(texto)
    self.aguarda_analise()
    pass
  
  def aprova_analise(self):
    if self.aguarda_analise:
      self.aguarda_analise()
      self.status()
      
    
    
