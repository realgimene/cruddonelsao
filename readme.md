# Interface de Gerenciamento de Usuários para Linux

Uma aplicação gráfica desenvolvida em Python para gerenciar usuários do sistema Linux (Lubuntu/Ubuntu), permitindo operações básicas de criação, modificação e exclusão de usuários através de uma interface amigável.

## Características

- ✅ **Listagem de Usuários**: Visualize todos os usuários do sistema com informações detalhadas
- ✅ **Criação de Usuários**: Crie novos usuários com configurações personalizadas
- ✅ **Modificação de Usuários**: Altere grupo principal, diretório home e shell
- ✅ **Exclusão de Usuários**: Remova usuários com opção de excluir diretório home
- ✅ **Alteração de Senhas**: Defina ou altere senhas de usuários
- ✅ **Gerenciamento de Grupos**: Adicione usuários a grupos adicionais
- ✅ **Verificação de Privilégios**: Verifica automaticamente se está rodando com privilégios root

## Requisitos

- Python 3.6 ou superior
- Sistema operacional Linux (testado no Lubuntu/Ubuntu)
- Privilégios de root ou execução via sudo
- tkinter (geralmente vem pré-instalado com Python)

### Instalação do tkinter (se necessário)

**Ubuntu/Debian/Lubuntu:**
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

**Fedora:**
```bash
sudo dnf install python3-tkinter
```

**Arch Linux:**
```bash
sudo pacman -S tk
```

## Instalação

1. Clone ou baixe este repositório
2. Certifique-se de que o Python 3 está instalado:
   ```bash
   python3 --version
   ```

## Uso

### Executar a aplicação

**IMPORTANTE**: Esta aplicação requer privilégios de root para funcionar corretamente.

Execute com sudo:
```bash
sudo python3 user_manager.py
```

Ou torne o arquivo executável e execute:
```bash
chmod +x user_manager.py
sudo ./user_manager.py
```

### Funcionalidades da Interface

1. **Lista de Usuários**: 
   - A lista mostra todos os usuários do sistema (UID >= 1000 e root)
   - Clique em um usuário para ver informações detalhadas

2. **Criar Usuário**:
   - Clique em "Criar Usuário"
   - Preencha o nome de usuário (obrigatório)
   - Defina senha, grupo principal, diretório home e shell
   - Marque a opção para criar diretório home automaticamente

3. **Deletar Usuário**:
   - Selecione um usuário na lista
   - Clique em "Deletar Usuário"
   - Confirme a exclusão e escolha se deseja excluir o diretório home

4. **Modificar Usuário**:
   - Selecione um usuário na lista
   - Clique em "Modificar Usuário"
   - Altere grupo principal, diretório home ou shell
   - Opção para mover conteúdo do diretório home

5. **Alterar Senha**:
   - Selecione um usuário na lista
   - Clique em "Alterar Senha"
   - Digite a nova senha e confirme

6. **Adicionar ao Grupo**:
   - Selecione um usuário na lista
   - Clique em "Adicionar ao Grupo"
   - Digite o nome do grupo

7. **Atualizar Lista**:
   - Clique em "Atualizar Lista" para recarregar a lista de usuários

## Segurança

⚠️ **AVISO**: Esta aplicação executa comandos do sistema que podem modificar configurações críticas. Use apenas se você tiver conhecimento adequado sobre gerenciamento de usuários Linux.

- Sempre execute com privilégios de root/sudo
- Faça backup antes de realizar operações em sistemas de produção
- Use com cuidado em ambientes de produção

## Comandos do Sistema Utilizados

A aplicação utiliza os seguintes comandos Linux:
- `useradd` - Criar usuários
- `userdel` - Deletar usuários
- `usermod` - Modificar usuários
- `chpasswd` - Alterar senhas
- `groups` - Listar grupos de um usuário

## Estrutura do Código

- `user_manager.py` - Aplicação principal com interface gráfica
- `requirements.txt` - Dependências do projeto (tkinter)

## Desenvolvimento

Este projeto foi desenvolvido para fins educacionais e demonstração de:
- Criação de interfaces gráficas com tkinter
- Execução de comandos do sistema via Python (subprocess)
- Interação com APIs do sistema (pwd, grp)
- Gerenciamento de privilégios e segurança

## Licença

Este projeto é fornecido como está, para fins educacionais.

## Suporte

Para problemas ou dúvidas, verifique:
- Se está executando com privilégios root/sudo
- Se o tkinter está instalado corretamente
- Se os comandos do sistema (useradd, userdel, etc.) estão disponíveis

