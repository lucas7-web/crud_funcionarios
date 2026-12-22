from flask import render_template, request, flash, redirect, url_for, make_response
from flask_login import login_user, login_required, logout_user, current_user
from datetime import datetime
from crud.db import db
from crud.models import Funcionarios, Usuario
from crud import loginmanager
from crud import app
from crud.models import hash
from validate_docbr import CPF
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from werkzeug.utils import secure_filename
from reportlab.lib.utils import ImageReader
import os


UPLOAD_FOLDER = os.path.join(app.root_path, 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


cpf_validator = CPF()

@loginmanager.user_loader
def load_user(id):
    usuario = db.session.query(Usuario).filter_by(id=id).first()
    return usuario

   
@app.route('/home')
@login_required
def home():
    return render_template ("home.html")  


@app.route("/", methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template("login.html")

    elif request.method == 'POST':
        email_usuario = request.form.get("emailform")
        senha_usuario = request.form.get("senhaform")

        usuario_login = Usuario.query.filter_by(
            email_usuario=email_usuario,
            senha_usuario=hash(senha_usuario)
        ).first()

        if not usuario_login:
            flash("USUARIO OU SENHA INVALIDOS", 'danger')
            return redirect(url_for("login"))
        
        login_user(usuario_login)
        return redirect(url_for("home"))


@app.route('/cadastro', methods=['GET', 'POST'])
@login_required
def cadastro():
    if request.method == 'GET':
        funcionario = db.session.query(Funcionarios).all()
        return render_template("cadastro.html", funcionario=funcionario)

    elif request.method == 'POST':

        cpf = request.form.get("cpf")
        
        # VERIFICANDO SE O CPF É VALIDO
        if not cpf_validator.validate(cpf):
            flash("CPF INVALIDO. TENTE NOVAMENTE")
            return redirect(url_for("cadastro"))

        # VERIFICANDO SE O CPF JA EXISTE
        cpf_existente = Funcionarios.query.filter_by(cpf=cpf).first()
        if cpf_existente:
            flash("JÁ EXISTE UM FUNCIONARIO COM ESSE CPF.", 'warning')
            return redirect(url_for("cadastro"))

        # Converte as datas para datetime.date
        data_nascimento = datetime.strptime(request.form.get("data_nascimento"), "%Y-%m-%d").date()
        data_emissao = datetime.strptime(request.form.get("data_emissao"), "%Y-%m-%d").date()

        # Criando objeto do funcionário
        novo_funcionario = Funcionarios(
            cpf=cpf,
            nome_completo=request.form.get("nome_completo"),
            data_nascimento=data_nascimento,
            sexo=request.form.get("sexo"),
            telefone=request.form.get("telefone"),
            email=request.form.get("email"),
            funcao=request.form.get("funcao"),
            departamento=request.form.get("departamento"),
            data_emissao=data_emissao,
            contrato=request.form.get("contrato"),
            salario=request.form.get("salario"),
            status=request.form.get("status")
        )

        # --- Upload de foto ---
        file = request.files.get('foto')
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            caminho = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)  # cria a pasta se não existir
            file.save(caminho)
            novo_funcionario.foto = filename  # armazena o nome do arquivo no banco

        db.session.add(novo_funcionario)
        db.session.commit()

        flash("FUNCIONARIO CADASTRADO COM SUCESSO", 'success')
        return redirect(url_for("home"))

@app.route('/lista')
@login_required
def lista_funcionarios():
    funcionarios = db.session.query(Funcionarios).all()
    return render_template('lista.html', funcionarios=funcionarios)


@app.route('/cadastrologin', methods=['POST', 'GET'])
def cadastrologin():
    if request.method == 'GET':
        return render_template("cadastrologin.html")

    elif request.method == 'POST':

        email_usuario = request.form.get("email_usuario")

        email_existente = Usuario.query.filter_by(email_usuario=email_usuario).first()
        if email_existente:
            flash("EMAIL DE USUARIO JA CADASTRADO", 'warning')
            return redirect(url_for('cadastrologin'))

        senha_usuario = request.form.get("senha_usuario")
        nome_usuario = request.form.get("nome_usuario")

        novo_usuario = Usuario(
            email_usuario=email_usuario,
            senha_usuario=hash(senha_usuario),
            nome_usuario=nome_usuario
        )

        flash ('Cadastro feito com sucesso', 'success')

        db.session.add(novo_usuario)
        db.session.commit()

        login_user(novo_usuario)

        return render_template('cadastrologin.html')
    
@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash ('VOCE FEZ LOGOUT', 'success')
    return redirect(url_for('login'))

@app.route('/<int:id>/atualizar', methods = ['GET','POST'])
def atualizar(id):
    funcionario = Funcionarios.query.filter_by(id=id).first()
    if request.method == 'POST':

        cpf = request.form.get("cpf")
        
        #VALIDAR CPF
        if not cpf_validator.validate(cpf):
            flash("CPF INVALIDO. TENTE NOVAMENTE")
        
        #CHECAR CPF EXISTENTE
        cpf_existente = Funcionarios.query.filter(
            Funcionarios.cpf == cpf,
            Funcionarios.id != id
        ).first()

        if cpf_existente:
            flash("Já existe um funcionário com esse CPF.", "warning")
            return render_template("atualizar.html", funcionario=request.form)

        Funcionarios.query.filter_by(id=id).update({
            'cpf': cpf,
            'nome_completo': request.form.get("nome_completo"),
            'data_nascimento': datetime.strptime(request.form.get("data_nascimento"), "%Y-%m-%d").date(),
            'sexo': request.form.get("sexo"),
            'telefone': request.form.get("telefone"),
            'email': request.form.get("email"),
            'funcao': request.form.get("funcao"),
            'departamento': request.form.get("departamento"),
            'data_emissao': datetime.strptime(request.form.get("data_emissao"), "%Y-%m-%d").date(),
            'contrato': request.form.get("contrato"),
            'salario': request.form.get("salario"),
            'status': request.form.get("status")
        })


        db.session.commit()
        return redirect(url_for('lista_funcionarios'))

    return render_template('atualizar.html', funcionario=funcionario)


@app.route('/<int:id>/deletar')
def deletar(id):
    funcionario = Funcionarios.query.filter_by(id=id).first()
    db.session.delete(funcionario)
    db.session.commit()
    flash("FUNCIONARIO DELETADO COM SUCESSO", 'success')
    return redirect(url_for('lista_funcionarios'))


from reportlab.lib.utils import ImageReader
import os

@app.route("/<int:id>/pdf")
def gerar_pdf_funcionario(id):
    funcionario = Funcionarios.query.get_or_404(id)

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 50  # ponto inicial do topo

    # --- Título ---
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawCentredString(width/2, y, "Ficha do Funcionário")
    y -= 40

    # --- Linha separadora ---
    pdf.setStrokeColor(colors.darkblue)
    pdf.setLineWidth(2)
    pdf.line(50, y, width-50, y)
    y -= 30

    # --- Foto ---
    if funcionario.foto:
        caminho_foto = os.path.join(app.root_path, 'static', 'uploads', funcionario.foto)
        try:
            pdf.drawImage(
                ImageReader(caminho_foto),
                x=width-150,          # posição horizontal (direita)
                y=height-180,         # posição vertical (topo)
                width=100,
                height=100,
                preserveAspectRatio=True,
                mask='auto'
            )
        except Exception as e:
            print("Erro ao adicionar foto no PDF:", e)

    # --- Dados Pessoais ---
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Dados Pessoais")
    y -= 20

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"ID: {funcionario.id}")
    y -= 18
    pdf.drawString(50, y, f"Nome: {funcionario.nome_completo}")
    y -= 18
    pdf.drawString(50, y, f"CPF: {funcionario.cpf}")
    y -= 18
    pdf.drawString(50, y, f"Data de Nascimento: {funcionario.data_nascimento.strftime('%d/%m/%Y')}")
    y -= 25

    # --- Contato ---
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Contato")
    y -= 20

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"E-mail: {funcionario.email}")
    y -= 18
    pdf.drawString(50, y, f"Telefone: {funcionario.telefone}")
    y -= 25

    # --- Profissional ---
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Profissional")
    y -= 20

    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"Função: {funcionario.funcao}")
    y -= 18
    pdf.drawString(50, y, f"Departamento: {funcionario.departamento}")
    y -= 18
    pdf.drawString(50, y, f"Data de Emissão: {funcionario.data_emissao.strftime('%d/%m/%Y')}")
    y -= 18
    pdf.drawString(50, y, f"Contrato: {funcionario.contrato}")
    y -= 18
    pdf.drawString(50, y, f"Salário: R$ {funcionario.salario}")
    y -= 18
    pdf.drawString(50, y, f"Status: {funcionario.status}")

    # Finalizar PDF
    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    response = make_response(buffer.getvalue())
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = f"inline; filename=funcionario_{id}.pdf"
    return response
