def test_C1_conserva_codigo_nombre_existencia_y_muestra_cantidad_sugerida():
    from inventario.reabastecimiento import listar_productos_a_pedir

    productos = [
        {
            'codigo': 'A01',
            'nombre': 'Arroz',
            'existencia_actual': 4,
            'existencia_minima': 10,
        }
    ]

    resultado = listar_productos_a_pedir(productos)

    assert resultado == [
        {
            'codigo': 'A01',
            'nombre': 'Arroz',
            'existencia_actual': 4,
            'existencia_minima': 10,
            'cantidad_sugerida': 16,
        }
    ]


def test_C2_solo_incluye_productos_con_existencia_actual_menor_o_igual_y_excluye_minima_cero():
    from inventario.reabastecimiento import listar_productos_a_pedir

    productos = [
        {'codigo': 'A01', 'nombre': 'Arroz', 'existencia_actual': 4, 'existencia_minima': 10},
        {'codigo': 'B02', 'nombre': 'Azucar', 'existencia_actual': 10, 'existencia_minima': 10},
        {'codigo': 'C03', 'nombre': 'Cafe', 'existencia_actual': 11, 'existencia_minima': 10},
        {'codigo': 'D04', 'nombre': 'Sal', 'existencia_actual': 0, 'existencia_minima': 0},
    ]

    resultado = listar_productos_a_pedir(productos)

    assert [producto['codigo'] for producto in resultado] == ['A01', 'B02']


def test_C3_calcula_cantidad_sugerida_con_doble_de_minima_y_trata_existencia_negativa_como_cero():
    from inventario.reabastecimiento import listar_productos_a_pedir

    productos = [
        {'codigo': 'A01', 'nombre': 'Arroz', 'existencia_actual': 4, 'existencia_minima': 10},
        {'codigo': 'B02', 'nombre': 'Frijol', 'existencia_actual': -3, 'existencia_minima': 10},
    ]

    resultado = listar_productos_a_pedir(productos)

    assert resultado == [
        {
            'codigo': 'A01',
            'nombre': 'Arroz',
            'existencia_actual': 4,
            'existencia_minima': 10,
            'cantidad_sugerida': 16,
            'error_inventario': False,
        },
        {
            'codigo': 'B02',
            'nombre': 'Frijol',
            'existencia_actual': -3,
            'existencia_minima': 10,
            'cantidad_sugerida': 20,
            'error_inventario': True,
        },
    ]


def test_C4_ordena_por_cantidad_sugerida_descendente_y_luego_por_codigo_ascendente():
    from inventario.reabastecimiento import listar_productos_a_pedir

    productos = [
        {'codigo': 'B02', 'nombre': 'Azucar', 'existencia_actual': 4, 'existencia_minima': 10},
        {'codigo': 'A01', 'nombre': 'Arroz', 'existencia_actual': 6, 'existencia_minima': 10},
        {'codigo': 'C03', 'nombre': 'Cafe', 'existencia_actual': 2, 'existencia_minima': 8},
        {'codigo': 'D04', 'nombre': 'Sal', 'existencia_actual': 5, 'existencia_minima': 0},
    ]

    resultado = listar_productos_a_pedir(productos)

    assert [producto['codigo'] for producto in resultado] == ['A01', 'B02', 'C03']
    assert [producto['cantidad_sugerida'] for producto in resultado] == [14, 16, 14]


def test_C5_marca_error_inventario_solo_en_existencias_negativas():
    from inventario.reabastecimiento import listar_productos_a_pedir

    productos = [
        {'codigo': 'A01', 'nombre': 'Arroz', 'existencia_actual': -1, 'existencia_minima': 10},
        {'codigo': 'B02', 'nombre': 'Azucar', 'existencia_actual': 4, 'existencia_minima': 10},
    ]

    resultado = listar_productos_a_pedir(productos)

    assert resultado[0]['codigo'] == 'A01'
    assert resultado[0]['error_inventario'] is True
    assert resultado[1]['codigo'] == 'B02'
    assert resultado[1].get('error_inventario') is False
