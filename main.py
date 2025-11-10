import csv
import os
from datetime import datetime, timedelta
from typing import List, Dict

class OrcamentoAluguel:
    def __init__(self):
        self.valores_base = {
            'apartamento': 700.00,
            'casa': 900.00,
            'estudio': 1200.00
        }
        
        self.acrescimos_quartos = {
            'apartamento': 200.00,
            'casa': 250.00
        }
        
        self.valor_contrato = 2000.00
        
    def calcular_aluguel(self, tipo_imovel: str, quartos: int, vagas_garagem: int, 
                        tem_criancas: bool, parcelas_contrato: int = 1) -> Dict:
        """
        Calcula o orçamento completo do aluguel
        """
        # Validar inputs
        if tipo_imovel not in ['apartamento', 'casa', 'estudio']:
            raise ValueError("Tipo de imóvel inválido")
        
        if parcelas_contrato < 1 or parcelas_contrato > 5:
            raise ValueError("Parcelas do contrato devem ser entre 1 e 5")
        
        # Calcular valor base
        if tipo_imovel == 'estudio':
            valor_base = self.valores_base['estudio']
            # Estúdio não tem quartos adicionais
            quartos = 1
        else:
            valor_base = self.valores_base[tipo_imovel]
            # Acréscimo por quartos adicionais
            if quartos > 1:
                valor_base += self.acrescimos_quartos[tipo_imovel] * (quartos - 1)
        
        # Calcular valor da garagem
        valor_garagem = 0
        if tipo_imovel in ['apartamento', 'casa']:
            valor_garagem = 300.00 * vagas_garagem
        elif tipo_imovel == 'estudio':
            if vagas_garagem > 0:
                valor_garagem = 250.00  # Primeiras 2 vagas
                if vagas_garagem > 2:
                    valor_garagem += 60.00 * (vagas_garagem - 2)

        
        # Aplicar desconto para apartamentos sem crianças
        desconto = 0
        if tipo_imovel == 'apartamento' and not tem_criancas:
            desconto = valor_base * 0.05
        
        # Calcular valor mensal final
        valor_mensal = valor_base + valor_garagem - desconto
        
        # Calcular parcela do contrato
        parcela_contrato = self.valor_contrato / parcelas_contrato
        
        return {
            'tipo_imovel': tipo_imovel,
            'quartos': quartos,
            'vagas_garagem': vagas_garagem,
            'tem_criancas': tem_criancas,
            'valor_base': valor_base,
            'valor_garagem': valor_garagem,
            'desconto': desconto,
            'valor_mensal': valor_mensal,
            'valor_contrato_total': self.valor_contrato,
            'parcelas_contrato': parcelas_contrato,
            'valor_parcela_contrato': parcela_contrato,
            'data_calculo': datetime.now()
        }

    def gerar_parcelas_anuais(self, orcamento: Dict) -> List[Dict]:
        """
        Gera as 12 parcelas mensais do orçamento
        """
        parcelas = []
        data_base = datetime.now()
        
        for i in range(12):
            data_vencimento = data_base + timedelta(days=30 * (i + 1))
            parcela = {
                'numero': i + 1,
                'data_vencimento': data_vencimento.strftime('%d/%m/%Y'),
                'valor': orcamento['valor_mensal'],
                'tipo': 'Aluguel Mensal'
            }
            parcelas.append(parcela)
        
        # Adicionar parcelas do contrato
        for i in range(orcamento['parcelas_contrato']):
            parcela_contrato = {
                'numero': f'C{i+1}',
                'data_vencimento': data_base.strftime('%d/%m/%Y'),
                'valor': orcamento['valor_parcela_contrato'],
                'tipo': 'Contrato Imobiliário'
            }
            # Inserir no início da lista
            parcelas.insert(i, parcela_contrato)
        
        return parcelas

    def salvar_csv(self, parcelas: List[Dict], nome_arquivo: str = None):
        """
        Salva as parcelas em arquivo CSV
        """
        if not nome_arquivo:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            nome_arquivo = f"orcamento_aluguel_{timestamp}.csv"
        
        with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
            writer = csv.DictWriter(arquivo, fieldnames=['numero', 'data_vencimento', 'valor', 'tipo'])
            writer.writeheader()
            writer.writerows(parcelas)
        
        return nome_arquivo

    def exibir_resumo(self, orcamento: Dict):
        """
        Exibe um resumo formatado do orçamento
        """
        print("\n" + "="*50)
        print("          ORÇAMENTO DE ALUGUEL - R.M")
        print("="*50)
        
        print(f"Tipo de Imóvel: {orcamento['tipo_imovel'].title()}")
        print(f"Quartos: {orcamento['quartos']}")
        print(f"Vagas de Garagem: {orcamento['vagas_garagem']}")
        print(f"Tem Crianças: {'Sim' if orcamento['tem_criancas'] else 'Não'}")
        
        print("\n--- DETALHAMENTO DO CÁLCULO ---")
        print(f"Valor Base: R$ {orcamento['valor_base']:.2f}")
        if orcamento['valor_garagem'] > 0:
            print(f"Acréscimo Garagem: R$ {orcamento['valor_garagem']:.2f}")
        if orcamento['desconto'] > 0:
            print(f"Desconto (sem crianças): R$ {orcamento['desconto']:.2f}")
        
        print(f"\nVALOR DO ALUGUEL MENSAL: R$ {orcamento['valor_mensal']:.2f}")
        
        print(f"\n--- CONTRATO IMOBILIÁRIO ---")
        print(f"Valor Total do Contrato: R$ {orcamento['valor_contrato_total']:.2f}")
        print(f"Parcelado em: {orcamento['parcelas_contrato']}x")
        print(f"Valor da Parcela: R$ {orcamento['valor_parcela_contrato']:.2f}")
        print("="*50)

def main():
    orcamento = OrcamentoAluguel()
    
    print("SISTEMA DE ORÇAMENTO - IMOBILIÁRIA R.M")
    print("="*40)
    
    try:
        # Coletar dados do usuário
        print("\nTipos de imóvel disponíveis:")
        print("1 - Apartamento")
        print("2 - Casa") 
        print("3 - Estúdio")
        
        tipo_opcao = input("\nEscolha o tipo de imóvel (1-3): ").strip()
        tipos = {'1': 'apartamento', '2': 'casa', '3': 'estudio'}
        tipo_imovel = tipos.get(tipo_opcao)
        
        if not tipo_imovel:
            print("Opção inválida!")
            return
        
        if tipo_imovel == 'estudio':
            quartos = 1
        else:
            quartos = int(input(f"Quantos quartos para {tipo_imovel}? "))
        
        vagas_garagem = int(input("Quantas vagas de garagem? "))
        
        tem_criancas = input("Há crianças no domicílio? (s/n): ").lower().strip() == 's'
        
        parcelas_contrato = int(input("Parcelar contrato em quantas vezes? (1-5): "))
        
        # Calcular orçamento
        resultado = orcamento.calcular_aluguel(
            tipo_imovel=tipo_imovel,
            quartos=quartos,
            vagas_garagem=vagas_garagem,
            tem_criancas=tem_criancas,
            parcelas_contrato=parcelas_contrato
        )
        
        # Exibir resumo
        orcamento.exibir_resumo(resultado)
        
        # Gerar parcelas anuais
        parcelas = orcamento.gerar_parcelas_anuais(resultado)
        
        # Salvar CSV
        salvar_csv = input("\nDeseja salvar as parcelas em arquivo CSV? (s/n): ").lower().strip() == 's'
        if salvar_csv:
            nome_arquivo = orcamento.salvar_csv(parcelas)
            print(f"Arquivo salvo como: {nome_arquivo}")
            
            # Exibir preview das parcelas
            print("\n--- PREVIEW DAS PARCELAS ---")
            for parcela in parcelas[:6]:  # Mostrar primeiras 6 parcelas
                print(f"{parcela['numero']:>3} | {parcela['data_vencimento']:10} | R$ {parcela['valor']:8.2f} | {parcela['tipo']}")
            if len(parcelas) > 6:
                print("... (mais parcelas no arquivo CSV)")
        
    except ValueError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")

if __name__ == "__main__":
    main()