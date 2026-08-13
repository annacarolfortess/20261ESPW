# #teste de matriz
#
# print('Catalogo')
#
# catalogo = [
#     ["Camisa azul", 59.90, 120, [38, 40, 42, 44]],
#     ["Tênis Runner", 199.90, 40],
# ]
#
# print(f'produto: {catalogo[0] [0]}')
# print(f'preço: {catalogo [0] [1]}')
# print(f'estoque: {catalogo [0] [2]}')
# print(f'tamanho: {catalogo [0] [3] [2]}')


def cadastrar_produto (catalogo, nome, preco, estoque):

    produto = [nome, preco, estoque]

    catalogo.append(produto)

    return catalogo

def exibir_catalogo(catalogo):

    for produto in catalogo:
        print(f'{produto[0]} - R$ {produto[1]:.2f} (estoque: {produto[2]})')


if __name__ == '__main__':

    novos_produtos = []
    novos_produtos = cadastrar_produto(novos_produtos, nome='Camisa azul', preco=89.90, estoque=120)
    novos_produtos = cadastrar_produto(novos_produtos, nome='Tenis Runner', preco=199.90, estoque=40)
    novos_produtos = cadastrar_produto(novos_produtos, nome='Boné Preto', preco=39.90, estoque=50)

    exibir_catalogo(novos_produtos)