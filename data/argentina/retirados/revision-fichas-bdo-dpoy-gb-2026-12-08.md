# Fichas de los ganadores de BDO, DPOY y Golden Boot (1931-1989)

Revisión del 08/12/2026, pedida por el usuario: "Por un lado... que toda la información que yo envié en mis listas esté correctamente cargada. Y por el otro, que toda la información esté completa: que el jugador tenga nombre y apellido, foto, puesto, dorsal, jerarquía, país, nacimiento, muerte, altura, peso, college, draft y personalidad. En el caso de la personalidad, de no haberla, se solicita que la randomices. No todos los jugadores tendrán rasgos, pero de no tenerlos, también avisa, por las dudas." Sobre el borrador `v.3.6.2.4` (la v3.6.2 con las listas de retirados del 07/12 y del 08/12).

## 1. Lo anotado en las listas, contra el archivo

`retirados-lista-control.py` con las seis listas guardadas (`retirados/listas/`, del 07/12 al 08/12): 928 cambios mirados. Todo está en el archivo salvo:

- **Alberto Márcico, personalidad "F L"** (lista del 07/12): quedaba "F", al azar (error de Claude al pasar su ficha al nombre con tilde, el 07/12). Corregido.
- Lo que una lista posterior volvió a cambiar (jerarquías de Simes, Alfaro Moreno, Micheli, Perfumo, Dellacha, Echegaray, Díaz de Lecea y otros): manda la última, que sí está.
- Los drafts antes de 1931 (Ferreyra, Benítez Cáceres, Sastre, Varallo, Alberti, Díaz de Lecea, Malazzo, Vasini, Cuello, Da Guia, Della Torre): pasan a 1931, la primera temporada de la liga.
- Comas y José Luis Rodríguez: el control los busca por el nombre y el año de la lista, que ahora son de su homónimo; lo anotado está en el jugador correcto, "Jorge Alberto Comas (1960)" y "José Luis Rodríguez (1965)".

## 2. Ficha completa (111 ganadores)

- "Vacío": el campo no tiene nada. La jerarquía siempre tiene valor (0 si no se anotó). "Sin draft": no tiene club de draft (los que llegaron del exterior).
- "Estimado": tiene valor, pero lo puso el archivo, no el usuario (altura y peso, los de su puesto y época, avisados solo si no se anotó ninguno de los dos; nacimiento, debut a los 20). En las leyendas de la base, la altura, el peso y el nacimiento son los de la base.
- Personalidad: la tienen los 111; 37 al azar (no la anotó el usuario).
- Sin nada vacío, nada estimado y con rasgos: 26: Alberto Zozaya, José Hipólito Fossa, Bernabé Ferreyra (1909), Francisco Varallo, Antonio Sastre (1911), Evaristo Barrera, José Manuel Moreno, Fernando Bello, Ricardo Alfredo Vaghi, Adolfo Pedernera, Ángel Labruna, René Pontoni, Alfredo Di Stéfano, Norberto Méndez, Juan Carlos Colman (1922), Amadeo Carrizo, Enrique Omar Sivori, José Sanfilippo, José Ramos Delgado, Ermindo Onega, Antonio Rattín, Roberto Perfumo, José Rafael Albrecht, Diego Maradona, Hugo Orlando Gatti, Omar Arnaldo Palma.

| Jugador | Premios | Vacío | Estimado | Rasgos |
|---|---|---|---|---|
| José Della Torre | DPOY 1932 | — | — | sin rasgos |
| Alberto Cuello | DPOY 1933 | — | — | sin rasgos |
| Fermín Díaz de Lecea | DPOY 1934 | — | altura y peso | sin rasgos |
| Delfín Benítez Cáceres | BDO 1935, Golden Boot 1940 | draft (sin draft) | — | — |
| Domingos Da Guia | DPOY 1935 | draft (sin draft) | — | — |
| Agustín Cosso | Golden Boot 1935 | — | altura y peso | — |
| Luis Vasini | DPOY 1936 | — | altura y peso | sin rasgos |
| Arsenio Erico | BDO 1937 1938 1939, Golden Boot 1937 1938 1939 | draft (sin draft) | — | — |
| Esteban Malazzo | DPOY 1937 | — | altura y peso | sin rasgos |
| Raúl Leguizamón | DPOY 1939 | — | altura y peso, nacimiento | — |
| Emilio Baldonedo | BDO 1940 | — | — | sin rasgos |
| Jorge Alberti | DPOY 1940 | — | nacimiento | sin rasgos |
| José Belermino Canteli | Golden Boot 1941 | — | — | sin rasgos |
| Rinaldo Martino | Golden Boot 1942 | — | altura y peso, nacimiento | — |
| Carlos Sosa | DPOY 1943 1944 | — | nacimiento | — |
| Atilio Mellone | Golden Boot 1944 | draft (sin draft) | altura y peso | sin rasgos |
| Mario Boyé | Golden Boot 1946 | muerte | — | — |
| Oscar Basso | DPOY 1946 | — | — | sin rasgos |
| Néstor Raúl Rossi | DPOY 1947 | — | nacimiento | — |
| Benjamín Santos | Golden Boot 1948 | dorsal, muerte | altura y peso, nacimiento | sin rasgos |
| Llamil Simes | BDO 1949 | — | altura y peso, nacimiento | sin rasgos |
| Juan José Pizzuti | Golden Boot 1949 1953 | — | nacimiento | — |
| Norberto Yácono | DPOY 1949 | — | nacimiento | — |
| Higinio Florentino García | DPOY 1950 1951 | — | altura y peso | — |
| Carlos Lacasia | Golden Boot 1950 | — | altura y peso | sin rasgos |
| Santiago Vernazza | Golden Boot 1951 | foto, muerte | altura y peso, nacimiento | — |
| Walter Gómez | BDO 1951 | draft (sin draft) | — | — |
| Félix Loustau | BDO 1952 | — | nacimiento | — |
| Pedro Dellacha | DPOY 1952 1955 | — | altura y peso | — |
| Eduardo Ricagni (1926) | Golden Boot 1952 | draft (sin draft) | — | sin rasgos |
| Rodolfo Micheli | BDO 1954 | — | altura y peso | sin rasgos |
| José Borello | Golden Boot 1954 | — | altura y peso | — |
| Humberto Maschio | BDO 1955 | — | nacimiento | — |
| Oscar Alberto Massei | Golden Boot 1955 | muerte | — | — |
| Juan Alberto Castro | Golden Boot 1956 | — | altura y peso | sin rasgos |
| Roberto Zárate | BDO 1957, Golden Boot 1957 | — | — | sin rasgos |
| Oscar Mantegari | DPOY 1957 | — | altura y peso | sin rasgos |
| Marcelo Echegaray | DPOY 1958 | — | altura y peso | sin rasgos |
| Rubén Marino Navarro | DPOY 1959 | — | altura y peso | — |
| Luis Artime | BDO 1962 1967, Golden Boot 1962 1963 1966 | muerte | — | — |
| Orlando Peçanha | DPOY 1962 | draft (sin draft) | — | — |
| Héctor Veira | Golden Boot 1964 | muerte | — | — |
| Oscar Más | BDO 1965 1969 | muerte | — | — |
| Juan Carlos Carone | Golden Boot 1965 | — | altura y peso, nacimiento | sin rasgos |
| Bernardo Acosta | Golden Boot 1967 | muerte | nacimiento | — |
| Oscar Malbernat | DPOY 1967 | — | nacimiento | — |
| Rodolfo Fischer | BDO 1968 | — | — | sin rasgos |
| Alfredo Obberti | Golden Boot 1968 | — | altura y peso | sin rasgos |
| Julio Meléndez | DPOY 1969 | muerte, draft (sin draft) | — | — |
| Carlos Alberto Bulla | Golden Boot 1969 | muerte | altura y peso, nacimiento | sin rasgos |
| Héctor Yazalde | BDO 1970 | — | — | sin rasgos |
| Norberto Madurga | DPOY 1970 | muerte | — | — |
| Delio Onnis | Golden Boot 1970 | muerte | — | — |
| Carlos Bianchi | BDO 1971, Golden Boot 1971 | muerte | — | — |
| Miguel Ángel López (1942) | DPOY 1971 | muerte | — | sin rasgos |
| Ángel Hugo Bargas | BDO 1972, DPOY 1972 | muerte | — | sin rasgos |
| Hugo Curioni | Golden Boot 1972 | muerte | altura y peso | sin rasgos |
| Miguel Ángel Brindisi | BDO 1973 | muerte | — | — |
| Daniel Buglione | DPOY 1973 | — | — | sin rasgos |
| Juan Antonio Gómez Voglino | Golden Boot 1973 | muerte | altura y peso | sin rasgos |
| Mario Alberto Kempes | Golden Boot 1974 | muerte | — | — |
| Miguel Ángel Raimondo | BDO 1974, DPOY 1974 | muerte | — | — |
| Héctor Scotta | BDO 1975, Golden Boot 1975 | muerte | — | — |
| Daniel Alberto Passarella | BDO 1976, DPOY 1976 1979 1980 1981 | muerte | — | — |
| Víctor Marchetti | Golden Boot 1976 | muerte | altura y peso, nacimiento | sin rasgos |
| Ubaldo Fillol | BDO 1977, DPOY 1977 | muerte | — | — |
| Norberto Outes | Golden Boot 1977 1978 | muerte | — | sin rasgos |
| Carlos Mazzoni | DPOY 1978 | muerte | altura y peso | sin rasgos |
| Carlos Morete | Golden Boot 1982 | muerte | — | — |
| Ricardo Bochini | BDO 1983 | muerte | — | — |
| Héctor Cúper | DPOY 1983 1984 | muerte | — | — |
| Víctor Ramos | Golden Boot 1983 | muerte | nacimiento | — |
| Alberto Márcico | BDO 1984 | muerte | nacimiento | — |
| Pedro Pablo Pasculli | Golden Boot 1984 | muerte | — | sin rasgos |
| Enzo Francescoli | BDO 1985 1986, Golden Boot 1986 | muerte, draft (sin draft) | — | — |
| Sergio Batista | DPOY 1985 | muerte | — | — |
| Jorge Alberto Comas (1960) | Golden Boot 1985 | muerte | — | — |
| Oscar Ruggeri | DPOY 1986 | muerte | — | — |
| Jorge Theiler | DPOY 1987 | muerte | — | — |
| José Luis Rodríguez (1965) | Golden Boot 1988 | muerte | altura y peso, nacimiento | sin rasgos |
| Roque Alfaro | BDO 1988 | muerte | — | sin rasgos |
| Jorge Pautasso | DPOY 1988 | muerte | altura y peso | sin rasgos |
| Carlos Alfaro Moreno | BDO 1989 | muerte | — | sin rasgos |
| Oscar Dertycia | Golden Boot 1989 | muerte | — | — |
| Juan Simón | DPOY 1989 | muerte | — | — |

Totales. Vacío: muerte 43, draft (sin draft) 9, dorsal 1, foto 1. Estimado: altura y peso 28, nacimiento 20. Sin rasgos: 37.

Personalidad al azar: Evaristo Barrera, Fermín Díaz de Lecea, Delfín Benítez Cáceres, Domingos Da Guia, Agustín Cosso, Luis Vasini, José Belermino Canteli, Atilio Mellone, Oscar Basso, Juan Carlos Colman (1922), Benjamín Santos, Carlos Lacasia, Santiago Vernazza, Félix Loustau, Eduardo Ricagni (1926), José Borello, Humberto Maschio, Oscar Alberto Massei, Juan Alberto Castro, Juan Carlos Carone, Bernardo Acosta, Alfredo Obberti, Carlos Alberto Bulla, Delio Onnis, Hugo Curioni, Juan Antonio Gómez Voglino, Héctor Scotta, Daniel Alberto Passarella, Víctor Marchetti, Norberto Outes, Carlos Morete, Víctor Ramos, Pedro Pablo Pasculli, Enzo Francescoli, Sergio Batista, Jorge Alberto Comas (1960), José Luis Rodríguez (1965).
