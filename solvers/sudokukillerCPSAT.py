from ortools.sat.python import cp_model
#from INSTANCES.instances import easy_data_1, medium_data_1, expert_data_1


# INSTÂNCIA NÍVEL FÁCIL

easy_data_1 = [
    #BLOCO 1
    ([(1,1),(1,2)],15), #coluna / linha
    ([(2,1)],1),
    ([(2,2)],8),
    ([(1,3),(2,3)],7), #coluna / linha
    ([(3,1),(4,1),(5,1)],12), #coluna / linha
    ([(3,2),(4,2)],12), #coluna / linha
    ([(3,3),(4,3),(4,4)],8), #coluna / linha
    #BLOCO 1

    #BLOCO 2
    ([(5,2),(5,3),(5,4)],16),
    ([(6,1),(7,1),(8,1),(7,2)],18),
    ([(6,2),(6,3),(7,3)],16),
    #BLOCO 2

    #BLOCO 3
    ([(9,1)],8),
    ([(8,2),(9,2)],6),
    ([(8,3),(8,4),(9,3),(9,4)],24),
    #BLOCO 3

    #BLOCO 4
    ([(1,4),(2,4),(2,5),(1,5),(1,6)],31),
    ([(3,4)],5),
    ([(3,5),(3,6),(2,6)],9),
    #BLOCO 4

    #BLOCO 5
    ([(6,4),(6,5)],10),
    ([(4,5),(5,5)],11),
    ([(4,6),(5,6),(5,7)],16),
    ([(6,6),(6,7),(7,7)],10),
    #BLOCO 5

    #BLOCO 6
    ([(7,4)],9),
    ([(7,5),(7,6)],12),
    ([(8,5),(9,5),(9,6),(9,7)],16),
    ([(8,6),(8,7),(8,8),(9,8)],20),
    #BLOCO 6

    #BLOCO 7
    ([(1,7),(2,7),(3,7),(4,7)],22),
    ([(1,8),(2,8)],7),
    ([(1,9),(2,9)],8),
    ([(3,8),(4,8),(5,8)],19),
    ([(3,9),(4,9)],12),
    #BLOCO 7

    #BLOCO 8
    ([(5,9),(6,9)],13),
    ([(6,8),(7,8)],12),
    #BLOCO 8

    #BLOCO 9
    ([(7,9),(8,9)],3),
    ([(9,9)],9),
    #BLOCO 9
]

# INSTÂNCIA NÍVEL MÉDIO

medium_data_1 = [
    #BLOCO 1
    ([(1,1),(1,2),(1,3)],6), #coluna / linha
    ([(2,1),(3,1),(2,2),(3,2),(2,3)],35),
    ([(3,3),(4,3)],10),
    #BLOCO 1

    #BLOCO 2
    ([(4,1),(4,2)],7), 
    ([(5,1),(5,2)],7), 
    ([(5,3),(5,4)],16), #coluna / linha
    ([(6,1),(7,1),(8,1)],21), 
    ([(6,2),(7,2)],9),
    ([(6,3),(7,3),(6,4),(7,4)],20), 
    #BLOCO 2

    #BLOCO 3
    ([(9,1),(9,2),(8,2)],15),
    ([(8,3),(9,3),(9,4)],10),
    #BLOCO 3

    #BLOCO 4
    ([(1,4)],4),
    ([(2,4),(3,4),(3,5)],9),
    ([(1,5),(2,5)],13),
    ([(1,6),(2,6),(2,7)],18),
    ([(3,6),(4,6)],9),
    #BLOCO 4

    #BLOCO 5
    ([(4,4),(4,5)],17),
    ([(5,5),(6,5)],6),
    ([(5,6),(6,6)],11),
    #BLOCO 5

    #BLOCO 6
    ([(8,4),(8,5),(7,5)],15),
    ([(7,6),(7,7)],8),
    ([(8,6),(8,7)],10),
    ([(9,5),(9,6),(9,7)],10),
    #BLOCO 6

    #BLOCO 7
    ([(1,7)],6),
    ([(1,8),(1,9),(2,9)],17),
    ([(2,8),(3,8)],4),
    ([(3,7),(4,7)],6),
    ([(3,9),(4,9)],12),
    #BLOCO 7

    #BLOCO 8
    ([(5,7),(5,8),(4,8)],20),
    ([(5,9),(6,9)],7),
    ([(6,7),(6,8),(7,8)],17),
    #BLOCO 8

    #BLOCO 9
    ([(7,9),(8,9)],10),
    ([(8,8)],4),
    ([(9,8),(9,9)],16),
    #BLOCO 9
]


# INSTÂNCIA NÍVEL EXPERT
expert_data_1 = [
    #BLOCO 1
    ([(1,1)],5), #coluna / linha
    ([(2,1),(3,1)],7),
    ([(1,2),(2,2)],6),
    ([(3,2),(4,2)],12),
    ([(1,3),(1,4)],10),
    ([(2,3),(3,3),(2,4),(3,4)],24),
    #BLOCO 1

    #BLOCO 2
    ([(4,1),(5,1),(5,2)],16), 
    ([(6,1),(7,1),(8,1)],20), 

    ([(6,2),(7,2)],12), #coluna / linha
    ([(4,3),(5,3),(4,4)],12), 
    ([(6,3),(6,4),(5,4)],16),
    #BLOCO 2

    #BLOCO 3
    ([(9,1),(9,2)],4),
    ([(8,2),(8,3),(7,3)],16),
    ([(9,3),(9,4),(8,4),(7,4)],20),
    #BLOCO 3

    #BLOCO 4
    ([(1,5),(1,6),(2,6),(3,6)],24),
    ([(2,5),(3,5)],5),
    #BLOCO 4

    #BLOCO 5
    ([(4,5),(5,5)],12),
    ([(6,5),(7,5)],7),
    ([(4,6),(4,7)],13),
    ([(5,6),(5,7),(6,6),(7,6)],17),
    #BLOCO 5

    #BLOCO 6
    ([(8,5),(9,5)],13),
    ([(8,6),(8,7)],7),
    ([(9,6),(9,7)],15),
    #BLOCO 6

    #BLOCO 7
    ([(1,7)],6),
    ([(1,8)],2),
    ([(1,9),(2,7),(2,8),(2,9)],23),
    ([(3,7),(3,8),(4,8)],11),
    ([(3,9),(4,9),(5,9),(5,8),(6,8)],24),
    #BLOCO 7

    #BLOCO 8
    ([(6,7),(7,7)],12),
    ([(6,9),(7,9)],7),
    #BLOCO 8

    #BLOCO 9
    ([(7,8),(8,8),(9,8)],19),
    ([(8,9),(9,9)],8),
    #BLOCO 9
]


def killer_sudoku_solver_cpsat(data):
    model = cp_model.CpModel()

    ORDEM = 9
    RAIZ = 3

    # Variáveis: cell[r][c][v] = 1 se célula (linha r, coluna c) tem valor v+1
    cell = {}
    for r in range(ORDEM):
        for c in range(ORDEM):
            for v in range(ORDEM):
                cell[(r, c, v)] = model.NewBoolVar(f"cell_r{r+1}_c{c+1}_v{v+1}")

    # 1) Cada célula tem exatamente um valor
    for r in range(ORDEM):
        for c in range(ORDEM):
            model.Add(sum(cell[(r, c, v)] for v in range(ORDEM)) == 1)

    # 2) Grupos 3x3 (blocos), linhas e colunas: cada valor aparece exatamente uma vez
    # construção de grupos igual ao MIP:
    groups = []

    # blocos 3x3
    for br in range(0, ORDEM, RAIZ):
        for bc in range(0, ORDEM, RAIZ):
            bloco = [(br + i, bc + j) for i in range(RAIZ) for j in range(RAIZ)]
            groups.append(bloco)

    # linhas
    for r in range(ORDEM):
        groups.append([(r, c) for c in range(ORDEM)])

    # colunas
    for c in range(ORDEM):
        groups.append([(r, c) for r in range(ORDEM)])

    # para cada grupo e para cada valor v, o valor aparece exatamente 1 vez no grupo
    for grp_idx, grp in enumerate(groups):
        for v in range(ORDEM):
            model.Add(sum(cell[(r, c, v)] for (r, c) in grp) == 1)

    # 3) Cages (killer): soma ponderada das células da cage == soma dada
    # também adiciono que cada valor v aparece no máximo 1 vez dentro da cage
    for cage_idx, cage in enumerate(data):
        celulas, soma = cage
        # celulas são dadas como (coluna, linha) no seu CPSAT original — certifique-se
        # de mapear para (r,c) zero-based: r = linha-1, c = coluna-1
        # além disso, o MIP usa pesos 1..9 para transformar escolha booleana em valor
        # valor_celula = sum_{v}( (v+1) * cell[r,c,v] )
        cage_sum_terms = []
        for (coluna, linha) in celulas:
            r = linha - 1
            c = coluna - 1
            cage_sum_terms.extend((v + 1) * cell[(r, c, v)] for v in range(ORDEM))
        model.Add(sum(cage_sum_terms) == soma)

        # impedir repetição do mesmo valor dentro da cage (<=1 para cada valor)
        for v in range(ORDEM):
            model.Add(sum(cell[(linha - 1, coluna - 1, v)] for (coluna, linha) in celulas) <= 1)

    # solver
    solver = cp_model.CpSolver()
    # parâmetros
    solver.parameters.max_time_in_seconds = 30.0  # opcional: limite
    solver.parameters.num_search_workers = 8
    solver.parameters.log_search_progress = False

    status = solver.Solve(model)

    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        # solução legível: linhas x colunas com valores 1..9
        for r in range(ORDEM):
            if r % RAIZ == 0 and r != 0:
                print("-" * (ORDEM * 2 + RAIZ - 1))
            row_str = ""
            for c in range(ORDEM):
                if c % RAIZ == 0 and c != 0:
                    row_str += "| "
                # encontrar valor v tal que cell[(r,c,v)] == 1
                val = None
                for v in range(ORDEM):
                    if solver.Value(cell[(r, c, v)]) == 1:
                        val = v + 1
                        break
                row_str += str(val) + " "
            print(row_str)
        print()
        print("Status:", solver.StatusName(status))
        print("Tempo (s):", solver.WallTime())
    else:
        print("Sem solução encontrada. Status:", solver.StatusName(status))


# Exemplo: chamar com a sua instância
# killer_sudoku_solver_cpsat(easy_data_1)
# killer_sudoku_solver_cpsat(medium_data_1)
# killer_sudoku_solver_cpsat(expert_data_1)


killer_sudoku_solver_cpsat(expert_data_1)

#easy_data_1   medium_data_1    expert_data_1