
####################################################

#Autor: Thales Marques Medeiros
#Coautor: Prof. José Patriocínio (casamentos em série, paralelo e duplo)

####################################################

from math import sqrt, log,acosh,pi, atan, tanh, tan

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np


# Casamentos de impedância

def plot_smith_chart(*values):
    fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})

    for value in values:
        magnitude, phase = np.abs(value), np.angle(value)
        ax.plot([phase], [magnitude], 'o', label=f'Ponto: {value}')

    ax.set_rlabel_position(22.5)  # set radial label position
    ax.set_theta_zero_location('N')  # set zero angle at the top
    ax.set_theta_direction(-1)  # set clockwise direction

    plt.title('Smith Chart')
    plt.legend()
    plt.show()


def zn (Z : complex, Z0 : complex) -> complex: # impedancia normalisada
    return Z/Z0

def yn (Y : complex, Y0 : complex) -> complex: # admitância normalisada
    return Y/Y0

def dn (d : complex, l : complex) -> complex: # distância normalisada

    return d/l

def casamento_quarto_de_onda(Z0: float, carga: complex):
    Zm = cmath.sqrt(Z0 * carga)  # Use cmath.sqrt for complex numbers
    result_text = f"Valor da carga inserida: {Zm:.3f} Ohms\n"
    result_text += "Valor do comprimento de linha da carga inserida: 0,25 do comprimento da linha"
    return result_text


def casamento_trecho_de_linha(Z0 : float, carga: complex, beta : float):

    Xl = carga.imag

    Rl = carga.real

    Z_inserida = math.sqrt(Z0*((pow(Xl,2)/(Rl-Z0))+Rl))

    ld = atan(Z_inserida * ((Z0 - Rl) / (Z0 * Xl))) / beta

    result_text = ''

    if (int((pow(carga.imag, 2) / (Rl - Z0)) + Rl) > 0) and (int((pow(Xl, 2) + pow(Rl, 2)) / Rl) >= Z0):

        result_text += '\nResultados:'
        MSGD1 = f'Valor da carga inserida: {Z_inserida} Ohms'
        MSGL1 = f'Valor do comprimento de linha da carga inserida: {ld} do comprimentoda linha".format(ld)'

        result_text += f"\n{MSGD1}\n{MSGL1}"

        return result_text

    else:

        result_text += f"\n ERRO: o método de resolução não é adequado."
        return result_text


def toco_simples_paralelo(ZL: complex, Z0, f, termination_option,B=0):
    print('TOCO SIMPLES EM PARALELO')
    result_text = ''
    XL = ZL.imag
    RL = ZL.real

    TGBL1 = ((XL + cmath.sqrt(RL * ((((RL - Z0) ** 2) + XL ** 2) / Z0))) / (RL - Z0))
    TGBL2 = ((XL - cmath.sqrt(RL * ((((RL - Z0) ** 2) + XL ** 2) / Z0))) / (RL - Z0))
    c = 299792458
    lambda_ = c / f

    Y0 = 1 / Z0

    if RL == Z0:
        TGBL1 = -XL / (2 * Z0)
        TGBL2 = XL / (2 * Z0)

    if float(TGBL1.real) >= 0:
        d1 = (lambda_ / (2 * pi)) * cmath.phase(TGBL1)
    else:
        d1 = (lambda_ / (2 * pi)) * (pi + cmath.phase(TGBL1))

    if float(TGBL2.real) >= 0:
        d2 = (lambda_ / (2 * pi)) * cmath.phase(TGBL2)
    else:
        d2 = (lambda_ / (2 * pi)) * (pi + cmath.phase(TGBL2))

    if termination_option == 'Curto Circuito':
        IN3 = 1
    else:
        IN3 = 2

    if IN3 == 1:  # [1] Para terminação em curto circuito
        if RL == Z0:
            TGBL1 = -XL / (2 * Z0)
            TGBL2 = XL / (2 * Z0)

        Bin1 = (((RL ** 2) * TGBL1) - ((Z0 - (XL * TGBL1)) * (XL + Z0 * TGBL1))) / (
                Z0 * ((RL ** 2) + ((XL + Z0 * TGBL1) ** 2)))
        Bin2 = (((RL ** 2) * TGBL2) - ((Z0 - (XL * TGBL2)) * (XL + Z0 * TGBL2))) / (
                Z0 * ((RL ** 2) + ((XL + Z0 * TGBL2) ** 2)))

        L1 = (lambda_ / (2 * math.pi)) * cmath.phase(Bin1 / Y0)
        L2 = (lambda_ / (2 * math.pi)) * cmath.phase(Bin2 / Y0)

        if L1 < 0:
            L1 += (lambda_ / 2)

        if L2 < 0:
            L2 += (lambda_ / 2)


    if IN3 == 2:  # [2] Para terminação em circuito aberto
        if RL == Z0:
            TGBL1 = -XL / (2 * Z0)
            TGBL2 = XL / (2 * Z0)

        Bin1 = (((RL ** 2) * TGBL1) - ((Z0 - (XL * TGBL1)) * (XL + Z0 * TGBL1))) / (
                Z0 * ((RL ** 2) + ((XL + Z0 * TGBL1) ** 2)))
        Bin2 = (((RL ** 2) * TGBL2) - ((Z0 - (XL * TGBL2)) * (XL + Z0 * TGBL2))) / (
                Z0 * ((RL ** 2) + ((XL + Z0 * TGBL2) ** 2)))

        L1 = -(lambda_ / (2 * math.pi)) * cmath.phase(Bin1 / Y0)
        L2 = -(lambda_ / (2 * math.pi)) * cmath.phase(Bin2 / Y0)

        if L1 < 0:
            L1 += (lambda_ / 2)

        if L2 < 0:
            L2 += (lambda_ / 2)


    if RL == Z0 and XL == 0:
        L1 = 0
        L2 = 0
        result_text = 'A carga está casada.'
    else:
        result_text += '\nResultados:'
        MSGD00 = f'zl = {zn(ZL,Z0)} impedância da carga normalizada.'
        MSGD0 = f'yl = {1/zn(ZL,Z0)} admitância da carga normalizada.'
        MSGD1 = f'd1 = {d1 / lambda_} em comprimentos de onda (distância em relação a carga).'
        MSGD2 = f'd2 = {d2 / lambda_} em comprimentos de onda (comprimento do toco)'
        MSGL1 = f'L1 = {L1 / lambda_} em comprimentos de onda'
        MSGL2 = f'L2 = {L2 / lambda_} em comprimentos de onda'
        result_text += f"\n{MSGD00}\n{MSGD0}\n{MSGD1}\n{MSGD2}\n{MSGL1}\n{MSGL2}"
        plot_smith_chart(zn(ZL,Z0), 1/zn(ZL,Z0))



    return result_text


def toco_simples_serie(YL:complex, Z0, f, termination_option):
    print( 'TOCO SIMPLES EM SÉRIE\n')

    GL=YL.real
    BL=YL.imag

    result_text = ''


    Y0 = 1 / Z0
    TGBL1 = ((BL + cmath.sqrt(GL * ((((GL - Y0) ** 2) + BL ** 2) / Y0))) / (GL - Y0))
    TGBL2 = ((BL - cmath.sqrt(GL * ((((GL - Y0) ** 2) + BL ** 2) / Y0))) / (GL - Y0))

    c = 299792458
    comprimento_onda = c / f

    if GL == Y0:
        TGBL1 = -BL / (2 * Y0)
        TGBL2 = BL / (2 * Y0)

    if TGBL1 >= 0:
        d1 = (comprimento_onda / (2 * pi)) * cmath.phase(TGBL1)
    else:
        d1 = (comprimento_onda / (2 * pi)) * (pi + cmath.phase(TGBL1))

    if TGBL2 >= 0:
        d2 = (comprimento_onda / (2 * pi)) * cmath.phase(TGBL2)
    else:
        d2 = (comprimento_onda / (2 * pi)) * (pi + cmath.phase(TGBL2))

    if termination_option == 'Curto Circuito':
        IN3 = 1
    elif termination_option == 'Circuito Aberto':
        IN3 = 2
    else:
        # Handle other termination options if needed
        result_text += 'Opção de terminação do toco inválida.\n'
        return result_text

    if IN3 == 1:
        if GL == Y0:
            TGBL1 = -BL / (2 * Y0)
            TGBL2 = BL / (2 * Y0)

        Xin1 = (((GL ** 2) * TGBL1) - ((Y0 - (BL * TGBL1)) * (BL + Y0 * TGBL1))) / (
                Y0 * ((GL ** 2) + ((BL + Y0 * TGBL1) ** 2)))
        Xin2 = (((GL ** 2) * TGBL2) - ((Y0 - (BL * TGBL2)) * (BL + Y0 * TGBL2))) / (
                Y0 * ((GL ** 2) + ((BL + Y0 * TGBL2) ** 2)))

        L1 = (-comprimento_onda / (2 * pi)) * cmath.phase(Xin1 / Z0)
        L2 = (-comprimento_onda / (2 * pi)) * cmath.phase(Xin2 / Z0)


        if L1 < 0:
            L1 += (comprimento_onda / 2)

        if L2 < 0:
            L2 += (comprimento_onda / 2)

    elif IN3 == 2:
        if GL == Y0:
            TGBL1 = -BL / (2 * Y0)
            TGBL2 = BL / (2 * Y0)

        Xin1 = (((GL ** 2) * TGBL1) - ((Y0 - (BL * TGBL1)) * (BL + Y0 * TGBL1))) / (
                Y0 * ((GL ** 2) + ((BL + Y0 * TGBL1) ** 2)))
        Xin2 = (((GL ** 2) * TGBL2) - ((Y0 - (BL * TGBL2)) * (BL + Y0 * TGBL2))) / (
                Y0 * ((GL ** 2) + ((BL + Y0 * TGBL2) ** 2)))

        L1 = (comprimento_onda / (2 * pi)) * cmath.phase(Z0 / Xin1)
        L2 = (comprimento_onda / (2 * pi)) * cmath.phase(Z0 / Xin2)

        if L1 < 0:
            L1 += (comprimento_onda / 2)

        if L2 < 0:
            L2 += (comprimento_onda / 2)

    if GL == Y0 and BL == 0:
        L1 = 0
        L2 = 0
        result_text += 'A carga está casada.\n'
    else:
        result_text += '\nResultados:\n'
        MSGD1 = f'd1 = {d1 / comprimento_onda} em comprimentos de onda\n'
        MSGD2 = f'd2 = {d2 / comprimento_onda} em comprimentos de onda\n'
        MSGL1 = f'L1 = {L1 / comprimento_onda} em comprimentos de onda\n'
        MSGL2 = f'L2 = {L2 / comprimento_onda} em comprimentos de onda\n'
        result_text += MSGD1
        result_text += MSGD2
        result_text += MSGL1
        result_text += MSGL2

    return result_text



def casamento_toco_duplo(YL: complex, Z0, f, d, termination_option):
    result_text = ''

    GL = YL.real
    BL = YL.imag

    c = 299792458
    lambda_ = c / f
    Y0 = 1 / Z0
    D = d * lambda_
    BETA = 2 * math.pi / lambda_
    TGBL = math.tan(BETA * D)
    LIMITEDAFAIXAPROIBIDA = Y0 * (1 + TGBL ** 2) / (2 * TGBL ** 2)
    LIM1 = (lambda_ / (2 * math.pi)) * math.atan(math.sqrt(-Y0 / (Y0 - 2 * GL)))
    LIM2 = (lambda_ / (2 * math.pi)) * math.atan(-math.sqrt(-Y0 / (Y0 - 2 * GL)))

    Bin11 = -BL + ((Y0 + math.sqrt(((1 + TGBL ** 2) * GL * Y0) - ((GL ** 2) * (TGBL ** 2)))) / TGBL)
    Bin12 = -BL - ((Y0 + math.sqrt(((1 + TGBL ** 2) * GL * Y0) - ((GL ** 2) * (TGBL ** 2)))) / TGBL)
    Bin21 = (Y0 * math.sqrt((Y0 * GL * (1 + TGBL ** 2)) - ((GL ** 2) * (TGBL ** 2)) + (GL * Y0))) / (GL * TGBL)
    Bin22 = -(Y0 * math.sqrt((Y0 * GL * (1 + TGBL ** 2)) - ((GL ** 2) * (TGBL ** 2)) + (GL * Y0))) / (GL * TGBL)

    if GL >= LIMITEDAFAIXAPROIBIDA or GL <= 0:
        MSGLIM1 = f'AJUSTE O VALOR DE d PARA QUE FIQUE ENTRE OS LIMITES {LIM1} E {LIM2}'
        MSGLIM2 = f'AJUSTE O VALOR DE GL PARA QUE FIQUE ENTRE OS LIMITES 0 E {LIMITEDAFAIXAPROIBIDA}'
        result_text = 'Erro', 'FAIXA PROIBIDA\n\n' + MSGLIM1 + '\n\nOU\n\n' + MSGLIM2
    else:
        if termination_option == 'Curto Circuito':
            L11 = (lambda_ / (2 * math.pi)) * math.atan(Y0 / Bin11)
            L12 = (lambda_ / (2 * math.pi)) * math.atan(Y0 / Bin12)
            L21 = (lambda_ / (2 * math.pi)) * math.atan(Y0 / Bin21)
            L22 = (lambda_ / (2 * math.pi)) * math.atan(Y0 / Bin22)

            L11 = L11 + (lambda_ / 2) if L11 < 0 else L11
            L12 = L12 + (lambda_ / 2) if L12 < 0 else L12
            L21 = L21 + (lambda_ / 2) if L21 < 0 else L21
            L22 = L22 + (lambda_ / 2) if L22 < 0 else L22

        elif termination_option == 'Circuito Aberto':
            L11 = (lambda_ / (2 * math.pi)) * math.atan(Bin11 / Y0)
            L12 = (lambda_ / (2 * math.pi)) * math.atan(Bin12 / Y0)
            L21 = (lambda_ / (2 * math.pi)) * math.atan(Bin21 / Y0)
            L22 = (lambda_ / (2 * math.pi)) * math.atan(Bin22 / Y0)

            L11 = L11 + (lambda_ / 2) if L11 < 0 else L11
            L12 = L12 + (lambda_ / 2) if L12 < 0 else L12
            L21 = L21 + (lambda_ / 2) if L21 < 0 else L21
            L22 = L22 + (lambda_ / 2) if L22 < 0 else L22

        result_text = f'L11 = {L11 / lambda_} em comprimentos de onda\n'
        result_text += f'L12 = {L12 / lambda_} em comprimentos de onda\n'
        result_text += f'L21 = {L21 / lambda_} em comprimentos de onda\n'
        result_text += f'L22 = {L22 / lambda_} em comprimentos de onda'

    return result_text




