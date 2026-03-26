from django.db import models
from django.core.validators import RegexValidator

class Estado(models.Model):
    nome = models.CharField(max_length=30)
    sigla = models.CharField(max_length=2, unique=True)

    class Meta:
        db_table = 'estado'
        #managed = False

    def __str__(self):
        return self.nome


class Cidade(models.Model):
    nome = models.CharField(max_length=30)
    estado = models.ForeignKey(Estado, on_delete=models.RESTRICT, db_column='estado_id')

    class Meta:
        db_table = 'cidade'
        #managed = False

    def __str__(self):
        return self.nome


class Cliente(models.Model):
    nome = models.CharField(max_length=45)
    sobrenome = models.CharField(max_length=45)
    data_nascimento = models.DateField()
    cpf = models.CharField(max_length=14, unique=True, validators=[RegexValidator(r'^\d{3}\.\d{3}\.\d{3}\-\d{2}$', 'CPF inválido')])
    email = models.CharField(max_length=60)
    logradouro = models.CharField(max_length=50)
    numero = models.CharField(max_length=6)
    bairro = models.CharField(max_length=30)
    cep = models.CharField(max_length=9, validators=[RegexValidator(r'^\d{5}\-\d{3}$', 'CEP inválido')])

    cidade = models.ForeignKey(Cidade, on_delete=models.RESTRICT, db_column='cidade_id')

    class Meta:
        db_table = 'cliente'
        #managed = False

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"


class Ator(models.Model):
    nome = models.CharField(max_length=45)
    sobrenome = models.CharField(max_length=45)
    data_estreia = models.DateField()

    class Meta:
        db_table = 'ator'
        #managed = False

    def __str__(self):
        return f"{self.nome} {self.sobrenome}"


class Genero(models.Model):
    descricao = models.CharField(max_length=45)

    class Meta:
        db_table = 'genero'
        #managed = False

    def __str__(self):
        return self.descricao


class ClassificacaoEtaria(models.Model):
    descricao = models.CharField(max_length=45)

    class Meta:
        db_table = 'classificacao_etaria'
        #managed = False

    def __str__(self):
        return self.descricao


class Tipo(models.Model):
    descricao = models.CharField(max_length=45)

    class Meta:
        db_table = 'tipo'
        #managed = False

    def __str__(self):
        return self.descricao


class ClassificacaoInterna(models.Model):
    descricao = models.CharField(max_length=45)
    valor_aluguel = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        db_table = 'classificacao_interna'
        #managed = False

    def __str__(self):
        return self.descricao


class Midia(models.Model):
    titulo = models.CharField(max_length=100)
    ano_lancamento = models.IntegerField()
    codigo_barras = models.CharField(max_length=13, unique=True)
    duracao_em_minutos = models.IntegerField()

    ator_principal = models.ForeignKey(
        Ator, on_delete=models.RESTRICT,
        related_name='ator_principal',
        db_column='ator_principal'
    )

    ator_coadjuvante = models.ForeignKey(
        Ator, on_delete=models.RESTRICT,
        related_name='ator_coadjuvante',
        db_column='ator_coadjuvante'
    )

    genero = models.ForeignKey(Genero, on_delete=models.RESTRICT, db_column='genero_id')
    classificacao_etaria = models.ForeignKey(ClassificacaoEtaria, on_delete=models.RESTRICT, db_column='classificacao_etaria_id')
    tipo = models.ForeignKey(Tipo, on_delete=models.RESTRICT, db_column='tipo_id')
    classificacao_interna = models.ForeignKey(ClassificacaoInterna, on_delete=models.RESTRICT, db_column='classificacao_interna_id')

    class Meta:
        db_table = 'midia'
        #managed = False

    def __str__(self):
        return self.titulo


class Locacao(models.Model):
    data_inicio = models.DateField()
    data_fim = models.DateField()
    cancelada = models.BooleanField()
    cliente = models.ForeignKey(Cliente, on_delete=models.RESTRICT, db_column='cliente_id')

    class Meta:
        db_table = 'locacao'
        #managed = False


class Exemplar(models.Model):
    codigo_interno = models.AutoField(primary_key=True)
    disponivel = models.BooleanField(default=True)
    midia = models.ForeignKey(Midia, on_delete=models.RESTRICT, db_column='midia_id')

    class Meta:
        db_table = 'exemplar'
        #managed = False

    def __str__(self):
        return f"Exemplar {self.codigo_interno} - {self.midia.titulo}"


class ItemLocacao(models.Model):
    id = None
    locacao = models.ForeignKey(
        Locacao,
        on_delete=models.RESTRICT,
        db_column='locacao_id'
    )
    exemplar = models.ForeignKey(
        Exemplar,
        on_delete=models.RESTRICT,
        db_column='exemplar_codigo_interno'
    )
    valor = models.DecimalField(max_digits=15, decimal_places=2)

    class Meta:
        db_table = 'item_locacao'
        unique_together = (('locacao', 'exemplar'),)
        #managed = False

