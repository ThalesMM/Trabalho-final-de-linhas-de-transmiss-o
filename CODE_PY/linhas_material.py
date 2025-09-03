

####################################################

#Autor: Thales Marques Medeiros

####################################################

from math import sqrt, log,acosh,pi, atan, tanh, tan
import cmath

# Funções gerais

def Γ_L(Z0: float, Z_fronteira: float) -> float: # Coeficiente de reflexão
    Zf = Z_fronteira
    return (Zf-Z0)/(Zf+Z0)
def Γ_s(Zs: float, Z0: float) -> float: # Coeficiente de reflexão
    Zf = Zs
    return (Zf-Z0)/(Zf+Z0)
def ROTE(Z0: float, Z_fronteira: float) -> float: # Razão de onda estacionária
    Γ=Γ_L(Z0,Z_fronteira)
    return (1+abs(Γ))/(1-abs(Γ))
def Vmax(Z0: float, Z_fronteira: float) -> float:
    Rote=ROTE(Z0, Z_fronteira)
    return ( 1-Γ_L(Z0, Z_fronteira) )*Rote

def Vmin(Z0: float, Z_fronteira: float) -> float:
    Rote=ROTE(Z0, Z_fronteira)
    V_M = Vmax(Z0, Z_fronteira)
    return V_M /Rote
def Zin_com_perdas(z0: complex, zl: complex, gama: complex, l: float) -> complex:
    # Impedâncias: Z0 (linha) , Zl (carga).
    # Constante de propagação: gama.
    # comprimento da linha: l.

    return z0 * (zl + z0 * tanh(gama * l)) / (z0 + zl * tanh(gama * l))

def Zin_sem_perdas(z0: complex, zl: complex, beta: float, l: float) -> complex:
    # Impedâncias: Z0 (linha) , Zl (carga).
    # Constante de propagação: beta.
    # comprimento da linha: l.

    return z0 * ( (zl + z0 * pow(-1,0.5) * tan(beta * l)) / (z0 + zl * pow(-1,0.5) * tan((beta * l))))
# Para o cabo coaxial
def R_distrbuido_coaxial(a : float, b: float, mi : float, f: float,sigma: float) -> float:
    return pow(2*pi,-1)*(pow(a,-1)+pow(b,-1))*sqrt((pi*f*mi)/sigma) # Ohme/m
def L_distrbuido_coaxial(a : float, b: float, mi : float) -> float:
    return (mi/(2*pi))*log(b/a) # H/m
def G_distrbuido_coaxial(a : float, b: float, sigma: float) -> float:
    return (2*pi*sigma)/log(b/a) # S/m
def C_distrbuido_coaxial(a : float, b: float, epslon : float) -> float:
    return (2*pi*epslon)/log(b/a) # F/m

# Para o cabo de condutores gêmeos
def R_distrbuido_gemeo(a : float, mi : float, f: float,sigma: float) -> float:
    return pow(a,-1)*sqrt((f*mi)/sigma) # Ohme/m
def L_distrbuido_gemeo(a : float, d: float, mi : float) -> float:
    return (mi/pi)*acosh(d/(2*a)) # H/m
def G_distrbuido_gemeo(a : float, d: float, sigma: float) -> float:
    return (pi*sigma)/acosh(d/(2*a)) # S/m
def C_distrbuido_gemeo(a : float, d: float, epslon : float) -> float:
    return (pi*epslon)/acosh(d/(2*a)) # F/m

# Para o cabo de condutores microfita
def R_distrbuido_microfita(w : float, mi : float, f: float,sigma: float) -> float:
    return 2/(δ(mi,f,sigma)*w*sigma)
def L_distrbuido_microfita(w : float, d: float, mi : float) -> float:
    return mi*d/w # H/m
def G_distrbuido_microfita(w : float, h: float, sigma : float) -> float:
    return sigma*w/h # H/m
def C_distrbuido_microfita(h : float, w: float, epslon : float) -> float:
    return epslon*w/h # H/m
def δ(mi : float, f: float,sigma: float) -> float:
    return 1/sqrt(pi*f*mi*sigma)

# Impedância característica com perdas (1) e sem perdas (0).
def Z0_característica ( L: float, C: float, R = 0.0 , G= 0.0, w = 1.0 ) -> complex:
    return sqrt((R+sqrt(-1)*w*L)/(G+sqrt(-1)*w*C))
def Z0_característica_poucas_perdas ( L: float, C: float, R = 0.0 , G= 0.0, w = 1.0 ) -> complex:

    return sqrt((L)/(G))*(1+sqrt(-1)*((G/(2*w*C))-(R/(2*w*L))))
def γ(L: float, C: float, R=0.0, G=0.0, w=1.0) -> complex:
    return cmath.sqrt((R + 1j * w * L) * (G + 1j * w * C))
def α( R = 0.0 , G= 0.0):
    return sqrt(R*G)
def β(L: float, C: float, w = 1.0 ):
    return w*sqrt(L*C)
def γ_sem_perdas(L: float, C: float,w)->complex:
    return cmath.sqrt(-1)*w*sqrt(L*C)
def α_sem_perdas():return 0
def β_sem_perdas(L: float, C: float, w = 1.0 ):
    return w*sqrt(L*C)
def Z0_característica_sem_perdas ( L: float, G : float) :

    return sqrt((L)/(G))
def Z0_característica_sem_distorção ( L: float, G : float) :

    return sqrt((L)/(G))
def γ_sem_distorção(L: float, C: float, R = 0.0 , G= 0.0, w = 1.0 )->complex:
    return sqrt(R*G)+cmath.sqrt(-1)*w*sqrt(L*C)
