# Registro de versiones del archivo de liga

Desde el 28/11/2026 (pedido del usuario) la carpeta guarda solo los archivos de
liga que hacen falta. Las demás versiones se borraron de la carpeta pero no se
pierden: siguen en el historial de git, y este registro dice qué tenía cada una,
su huella (sha256) y en qué commit está. El detalle de cada cambio está en la
bitácora de `TRASPASO.md` (§9).

**Quedan en la carpeta:**
- `BBGM_Argentina_2026_v.2.0_futbol.json`: la base de la fase 2 (`armar-v2.sh` arma todo desde ella).
- Las tres últimas versiones (hoy v3.6.1, v3.6.2 y v3.6.3): para comparar con la anterior y por si el usuario juega sobre una de ellas (`desde-juego.ts` necesita esa base).

**Cómo recuperar una versión borrada** (sin armarla de nuevo):

```bash
git show COMMIT:data/argentina/ARCHIVO.json > ARCHIVO.json
```

La huella de la tabla sirve para comprobar que es la misma (`sha256sum`). También
se puede armar de nuevo desde ese commit (`git checkout COMMIT` y `armar-v2.sh`):
tiene que dar la misma huella.

Al sacar versiones de la carpeta en el futuro, agregarlas acá con el mismo
formato (versión, fecha, huella, commit, qué cambió).

| Versión | Fecha | Huella (sha256) | Commit | Qué cambió | En la carpeta |
|---|---|---|---|---|---|
| v1.62 (2023) | 2026-11-13 | `1892e3b6938b73fbde3a0d7511dbbae06c372243b71fcd8cffb27e9dff9511c9` | `72bb1563c` | Add Argentina 2023 league file and fix missing positions | no |
| v1.63 (2023) | 2026-11-13 | `df7952a9d7285833a63aab8f8cabd595588318a191c97c3208a3524855bd75a5` | `72bb1563c` | Add Argentina 2023 league file and fix missing positions | no |
| v1.64 (2023) | 2026-11-13 | `c6722493c822ae52c7dd34080f12a5dbeecd864b8669022f89e389f5627df0e9` | `48a1bf92d` | Update player bio settings for Argentina league (v1.64) | no |
| v1.66 (2023) | 2026-11-13 | `f352ddefa107e326896ab6b88d4ac040f44523484d18e4e4f47e671441507b75` | `8e3967655` | League file v1.66 for the official game | no |
| v1.67 (2023) | 2026-11-13 | `c1d02ea0119b793b06f538858b7d7d99f9399c02784b7c824cd6851ae6591967` | `31fa543f7` | League file v1.67: 2026 teams, zone schedule, position-based drafts | no |
| v1.68 (2023) | 2026-11-13 | `81a3b08e33ad559320a279f6f124e77d8cbcfe10d216a617a862a5e353d09413` | `a60acd65e` | League file v1.68: inactive teams for the 2026 lower divisions | no |
| v1.69 (2023) | 2026-11-14 | `18af93135a5c0991920668a2c0d0544f4216adf4fe808a0ede858f2c69f590fe` | `f6fdf24e9` | League file v1.69: team edits by the user, 70-prospect drafts | no |
| v1.70 (2023) | 2026-11-14 | `adc5957f0c887764325bcc8813749cdf554781030d83f1564af20d2a9df19b80` | `6735fe261` | League file v1.70: division, abbreviation and nickname fixes | no |
| v1.71 (2023) | 2026-11-14 | `8ec104622f603431d51618015fbb3247c9ee10421fd147140bd637aec90db03c` | `392cd2910` | League file v1.71: real population for every club | no |
| v1.72 (2023) | 2026-11-14 | `fbe85ff1738215cf97746bf590e2a91c214497d84a02b9d8755b79017403d83f` | `139625bc2` | logos de Atlanta, Almagro, Armenio, Ferro, Olimpo y Sarmiento (R) | no |
| v1.73 (2023) | 2026-11-14 | `69ebd1729aa4c3cd7f09c0c81f9f8e079bf516cb7d57c81146d51b84248d2301` | `e9ad8df2c` | Partido de las Estrellas activado (Metropolitano vs Federal, 18 por equipo) | no |
| v2.0 | 2026-11-14 | `1de98b614b66634fec8dd7341577a33321da83d91409918378700ea20e76f6e7` | `fffd12c54` | temporada 2026, presupuestos iguales y lesiones de fútbol | sí |
| v2.1 | 2026-11-14 | `39bc2091b28e1568fba4d158c1b382c4b931fab1c21d8a28023ffdc2937ef58d` | `caca825b6` | plantel 2026 de Deportivo Riestra y planteles de 22 a 36 | no |
| v2.2 | 2026-11-14 | `dc82ac6e6245f4114e7a2e6bac6b12d4ec4e140a890322f1e0c2594ba032a5c8` | `7880d7509` | Riestra completo, con draft (club de debut) y College | no |
| v2.3 | 2026-11-14 | `e047fbb234db5f50a664b70b7cbc732e622d7413002a5a91aec34ae395e72400` | `ce7eae149` | corrige el pid vacío de los jugadores de Riestra | no |
| v2.4 | 2026-11-14 | `aefa08ebf432e2f4c6a25defc6b226b8ddceb9dbcb800cd1be76a14440fbafb0` | `c5431cb3e` | plantel 2026 de Boca Juniors | no |
| v2.4.1 | 2026-11-14 | `aa5d8e9f6dcfae2bd0c2153db33a76c382906d2cc475939875fa8015c1271696` | `30ca25eb4` | OVR de Boca y Riestra en escala amplia | no |
| v2.4.2 | 2026-11-14 | `cd66f5ab4743c7fb75a125a81d07a6fbcf058207032c749313bd4a197cc218d3` | `a73ec39f6` | economía achicada y OVR de Boca revisados | no |
| v2.5 | 2026-11-14 | `e97bf7158827b13b2db141603e10a3911ada956f3fc7170c5cb776aea785c4b4` | `cbc901b1f` | plantel 2026 de River Plate | no |
| v2.5.1 | 2026-11-14 | `f3e19a98c132b2e3c3f5dd213413591fc3cf1c8e17bea6f812dc66fa2d3d704a` | `9e9ac87d0` | OVR de River revisados con el criterio del usuario | no |
| v2.5.2 | 2026-11-14 | `288df4c88f205b186a47f065eee640f00c0e4821865bd71f42f983c4326cbf1d` | `e41ab2816` | últimos ajustes de OVR en River | no |
| v2.7 | 2026-11-15 | `c2abab44c0bd628eddc99e525f685557cafac943da6dc6b0eb29367d7e192524` | `0f64ddf8c` | planteles 2026 de Racing y San Lorenzo | no |
| v2.7.1 | 2026-11-15 | `16e5ad01219764ddc4dd4085f2f84e4c35fd740544ac77baa16a1871bc1f55fd` | `8da4dfeb2` | San Lorenzo +1, Farías 69 junto a Auzmendi | no |
| v2.8 | 2026-11-15 | `6761b08be27d4525fa0e8e102aad6f59cdc3945fb73606236ddbb059e6725ebc` | `6daf3dacb` | plantel 2026 de Independiente y banderas | no |
| v2.8.1 | 2026-11-15 | `49fe11418180afcc077267f8cdf8e3e781f2322b0786c1a184219c07f4faeff1` | `45b16d6a4` | revisión de los seis planteles por posición | no |
| v2.8.2 | 2026-11-15 | `10a1915d078c3e8c43e0ff5b04b93b9a913ad2f3a3fd234f0e23e8d54d5f86b9` | `ad338b61f` | escalera de pivotes y volantes revisada | no |
| v2.8.3 | 2026-11-15 | `d8d8fa90ebbe3f975c293f3847a38447eb916eed419bb342952c292ebff67321` | `e199c9225` | altura exacta, hype y estrategia según la tabla anual | no |
| v2.8.4 | 2026-11-15 | `7b62ebd94259cd6a5c5c0d387bb9255355b26d83fdd4f07e53f6fa2363ee0079` | `7d0a00525` | ajustes de liga y transcripción de Central y Estudiantes | no |
| v2.10 | 2026-11-16 | `2e5bdfc4c80e767efe0a4d2115ee655d65c371c3f4c8d6161a2049b5fd1dd377` | `c13e79a9e` | planteles 2026 de Rosario Central y Estudiantes | no |
| v2.10.1 | 2026-11-16 | `87d4cca9c8d2589409a3eb0311e90894ecc732c7b446008080ff010951e9d454` | `c7ae4b950` | segunda revisión de Central y Estudiantes | no |
| v2.10.2 | 2026-11-16 | `8a9892c58536bf3276aaf9aefdf53afef37519c3e2fdbbea49b093eb0037124b` | `ab5539998` | ajustes del usuario en Central y Estudiantes | no |
| v2.10.3 | 2026-11-17 | `80c36caeb252d445063b2b8252d186b9ca79c4709de64eafc12f5478ff09ca43` | `c946d98a7` | fotos y ajustes del usuario en los ocho planteles | no |
| v2.10.4 | 2026-11-17 | `048dbb6470b207ee795899845fdf6cd793475abf4309155536e9986881bc4359` | `71422ffc9` | College con el club del draft y fotos faltantes | no |
| v2.10.5 | 2026-11-17 | `6663877b69d10af86717b321fd814f03e074be6b02cfdc760d9deb58137f7927` | `c36e47cc0` | clubes del Torneo del Interior 2027 como inactivos | no |
| v2.10.6 | 2026-11-17 | `ec8dbc09beae33e836e3b658ea03544bee7a1d142e92455516d5ca4a36798302` | `e658b8589` | datos de equipos del usuario y 150 prospectos recuperados | no |
| v2.10.7 | 2026-11-17 | `8f27a7ef45aae2592e96308ef43eff7585cd363d76443162dafa585bfcf964f9` | `9dafc8fb0` | El Porvenir pasa a PVN y estadio de Laishí en 1000 | no |
| v2.10.8 | 2026-11-19 | `69da4381e08f09f2041a4048c2ec44c4912182a91ae45804c68913f1b0a99e15` | `5922859ef` | auditoría completa y correcciones | no |
| v2.11 | 2026-11-19 | `28ec4938ee7c941c524e2aa810c39ea390064576997c647e3ba53cd895e6d7d1` | `749e36e3f` | plantel 2026 de Argentinos Juniors | no |
| v2.11.1 | 2026-11-19 | `62794a234ce3934e00d54a9f7fc7d99bcfc8504b0d5ee9c91d3f78ce91cf18bb` | `77d8378af` | ajustes de Argentinos | no |
| v2.12 | 2026-11-19 | `58701dd18b9eceaa52775e87ace54ac113731c5f03651a9587cc190e789121a5` | `7b4da15c4` | plantel 2026 de Vélez y rasgo de lealtad | no |
| v2.12.1 | 2026-11-19 | `0fbde6d374155782a45c5af02958cce08643c9dab8a1d897d42e27784dad0925` | `927061ef7` | Feler y T. Aguirre, ajustes de Vélez | no |
| v2.12.2 | 2026-11-20 | `04c8fe25bd5a7d6b0bf4cba46eebcdacb709acb8666ef827b6b91c97bcc0e92b` | `5bb3dc417` | fotos y ajustes del usuario; traspaso de sesión | no |
| v2.13 | 2026-11-20 | `d1f8958b864880ccf2590702687ce88353a342e0f7602dd73c30c76a4ebf534f` | `d002ed5b1` | plantel 2026 de Independiente Rivadavia | no |
| v2.13.1 | 2026-11-20 | `73b41b62fb5bd33a1e84c4a4eb8fd458136c6c6cb698dca6eae0929434ed94e6` | `94eb3ea2e` | OVR de Independiente Rivadavia con el criterio corregido | no |
| v2.13.2 | 2026-11-20 | `74ebe048339dfc7532ac1ccf6f3bf31413218cabcd38be30d58e53596b365f2d` | `91f39a442` | Studer 68, Salas 63 y lealtad de Arce | no |
| v2.14 | 2026-11-20 | `d0185a335b75eb843f7f270b7ef574d3904982d6670a31d8287d2a1cddc55e70` | `87fd2d80f` | plantel 2026 de Gimnasia y Esgrima La Plata | no |
| v2.14.1 | 2026-11-20 | `3261759046e684afd732399aeed1d22fc6f9cc3bb8543dc482233eae6a7e38d5` | `b88580f90` | Gimnasia corregido y revisión general de OVR | no |
| v2.14.2 | 2026-11-20 | `e80a50f150a6f1b77520484b0fc8a0675ceb5246be31d868a8561dec8e27be15` | `b737b0018` | correcciones del usuario y revisión de IRM, River y Riestra | no |
| v2.14.3 | 2026-11-20 | `b05d3abcbb6d7e7dcf65708db021b2d6796b6fa98165682a494c5280dc0fef4b` | `017c0ddc3` | valores fijos aceptados por el usuario | no |
| v2.15 | 2026-11-20 | `ba8a6c4711eb6f1c737c77842c310966f13208b6c2068e80e02cd0af2b92738d` | `4b11d8de2` | plantel 2026 de Lanús | no |
| v2.15.1 | 2026-11-20 | `a3584c884a321924db5f4523438e75de9c40ef4b199a987dd5c296b54adbd131` | `3c1c40454` | correcciones de Lanús y capitanes | no |
| v2.15.2 | 2026-11-20 | `21ba8f412b374b04961a02a5eb8f529a7d7abca88edfc67af9bb310083033999` | `00b4289d6` | Canale, M. Moreno, Salvio y Cambeses | no |
| v2.15.3 | 2026-11-20 | `d7cc5ebd8fb843e17e081e933016a33fbcc1702f0fa2864c71bef4170649e973` | `2b1b13cd4` | fotos y ajustes del usuario, sin la bienvenida de Unión | no |
| v2.15.4 | 2026-11-20 | `9ed73f1dc09d2ee417e73549d39ea81d4d5a1115337d7674f84d76f7303f1b1e` | `cb60d162e` | forma 2 de los ratings (mismos OVR) | no |
| v2.15.5 | 2026-11-20 | `b8298c94701d781996f2e99e7fff93e068903dd1067750a36551f09fedffa9b8` | `416ead234` | arquetipos de juego del usuario (mismos OVR) | no |
| v2.15.6 | 2026-11-20 | `edccfe85a22b53ad19187437d579e8da3b2f9423106fc7fd327c9d11cf65cb9f` | `4d3e05806` | techo de ratings en 95 (mismos OVR) | no |
| v2.15.7 | 2026-11-20 | `0188125a6827ee184907a3c70d7afa55db4e868bd1c0b5d379d3cdbf3879e014` | `3a00495ef` | prospectos generados con nivel más bajo y forma 2 | no |
| v2.15.8 | 2026-11-20 | `61cfa9bd9b27dd7cc37c945a868e4e6dc54435ff690790e85434c13a99f5cafc` | `9351ef224` | fotos de Cena (IRM) y Zalazar (GIM) | no |
| v2.16 | 2026-11-21 | `80b5acbba54176f520ee75020523959d7ff44b6bb15cf1b5a94853149f6155af` | `e4468e3cc` | Argentina v2.16 Huracán y v2.17 Talleres | no |
| v2.17 | 2026-11-21 | `bbf3b6a4e18b9eec10034ad4a2408eb981c13addc412e6d901745fff11a67c99` | `e4468e3cc` | Argentina v2.16 Huracán y v2.17 Talleres | no |
| v2.17.1 | 2026-11-21 | `bd586af28eced63b77824542e89ff83c4b09fbdb1387b84b795ccf19e7e8a17b` | `6eac58140` | correcciones del usuario a Huracán y Talleres | no |
| v2.17.2 | 2026-11-21 | `7d9e0b3c328a18c081f1fa1ef8fd058473397628013051dc5a25b2cfe2661682` | `a9d2aecac` | forma 3, delanteros sin ins y dnk inflados (mismos OVR) | no |
| v2.17.3 | 2026-11-21 | `e2c35e35d7ca97a9248c1481045b186ef0773ff661ae37cf18bdeb897bbd3d8a` | `626d3de4d` | fotos de HUR y TAL desde el juego, Arce goleador+, Baroni 52 y Dávila 51 | no |
| v2.18 | 2026-11-21 | `1f7cc8b19da19db99d1cb2a2ac601f1688c0e5cc09d7f4421f35b9ef55a3de33` | `c63124591` | plantel 2026 de Belgrano | no |
| v2.18.1 | 2026-11-21 | `d994c28eb01acd9a4f2ee90570af3baf098b13a1213908a546330b5d0b8005d9` | `8c4fe62d2` | correcciones a Belgrano y propuesta de juveniles | no |
| v2.18.2 | 2026-11-21 | `8c35b04349d593b391c0b0e6449bd22650bffb96472a6b832f770cb2d480050b` | `53eb693c8` | menores de 19 normalizados (rendimiento + valor de mercado) | no |
| v2.19 | 2026-11-21 | `370e83f4b60ee4c0710f6730755c7c540b45bc9ec598d54b10d7c0ad58b3c46d` | `530bbd8c0` | plantel 2026 de Instituto | no |
| v2.19.1 | 2026-11-21 | `dd42446a486106f22f64d6ca9bab88bbcdb4488e0c477546f1f0f9be683571e9` | `74e168265` | correcciones a Instituto, Lodico 63 y tablas de reserva | no |
| v2.19.2 | 2026-11-21 | `1cd1d36a63d9cacbf053f65de845b8182a6f5e3e9ad6abbecf515ef0ad0e96d0` | `505e2cb6c` | segunda revisión de juveniles con la reserva (aceptada) | no |
| v2.19.3 | 2026-11-22 | `4b164b5c1ab5c1cb8457b4d9e0d937963ac72fa826c1f18470293e6fe9893e46` | `705d2b46b` | Argentina v2.19.3 (liga del usuario) y v2.20: plantel 2026 de Newell's | no |
| v2.20 | 2026-11-22 | `cc5bae4e4f3f35b054a74cb8cc72daafde10a9ccaf2145f8e2ff05f401e13284` | `705d2b46b` | Argentina v2.19.3 (liga del usuario) y v2.20: plantel 2026 de Newell's | no |
| v2.20.1 | 2026-11-22 | `f7cf64397d577c2a7fd72466eaa975f5fdc217b9a1dc8845b62375838c5283fd` | `3e6412197` | Argentina v2.20.1 (revisión de NOB) y v2.21: plantel 2026 de Estudiantes de Río Cuarto | no |
| v2.21 | 2026-11-22 | `014cc57533b86d6384bbc2bf4697562b385112d16010deafc8e6d8798e2499a5` | `3e6412197` | Argentina v2.20.1 (revisión de NOB) y v2.21: plantel 2026 de Estudiantes de Río Cuarto | no |
| v2.21.1 | 2026-11-22 | `684d3bafa0f126dcc0c3da180ff2b8e49d314cfaa2c6a4918d444460d58bef62` | `d19969d50` | arqueros de Estudiantes RC; traspaso de sesión | no |
| v2.22 | 2026-11-22 | `454940eef903eb010dbd7f04e2f07efcbbe6f81965c38623171dfffd8520b9c7` | `e6d850334` | plantel 2026 de Unión | no |
| v2.22.1 | 2026-11-22 | `f53b65b06f2e22d26477cf97b92e897c6c55553aa7c75ca7fff6ccc6d77990d1` | `4a64a3663` | correcciones del usuario a Unión y Driussi 68 | no |
| v2.22.2 | 2026-11-23 | `b6377ca11114bc064f787ec38719130e87867a4a437b51808a6782b84c7a7c7a` | `79362d9a7` | revisión general de OVR (52 cambios) y Gomes Gerth 7 partidos | no |
| v2.23 | 2026-11-23 | `9dcf264b3f24f980c08dc62f623364827134fe2437592749677e39a2b7674896` | `cc9a00188` | plantel 2026 de Barracas Central | no |
| v2.23.1 | 2026-11-23 | `2f9773a5271de31621b165de51b5aea44abbfdcf07af17ef7c96bee177b9500d` | `962ce2ff1` | segunda revisión de OVR y escala abierta hacia abajo | no |
| v2.23.2 | 2026-11-23 | `6123fb70d6aa348825d13b11720d13e0ce6b99d63cfb52f6b4717d165f12ece0` | `476fa7e87` | escala nueva en todo el archivo, sueldos y decisiones del usuario | no |
| v2.23.3 | 2026-11-23 | `cccbdbaef32d09f6d0513924ca8e4cf333efd1d6680002990e5418a9db0b091b` | `9f65a3807` | Rendimiento completo de los 13 primeros, INR, Rick y premios en inglés | no |
| v2.23.4 | 2026-11-23 | `38371ad8f7637ffcd089c941885d27b51b65ce3dba01abd845ae0c0d5a55966a` | `c17fd8017` | propuestas aceptadas, segunda revisión de la escalera y capitanes ganadores | no |
| v2.23.5 | 2026-11-23 | `62e9d668eeb57c101ae07d7f1257a30cf3756e30cd16e4e01f5bb7ad59ee2137` | `9063e235f` | Villa y Matías Fernández 71; análisis de composites y capitanes | no |
| v2.23.6 | 2026-11-23 | `7dca4d57d2321f6386bb5abb5eb5a696e9456d8c5e0a7094e321819be3929bff` | `912e06c10` | forma 4 de los ratings (composites y capitanes) | no |
| v2.23.7 | 2026-11-24 | `e52f1e4c4936c1e3b8599ed30fe005a0aef0d099ae02991d492dd559ce0d6cd3` | `45316bc29` | fotos de todos los clubes (liga del usuario) | no |
| v2.23.8 | 2026-11-24 | `c3f23048f6433502f0ea9b98aa8680e7d46a15b47ae353798a3ce05881ccb3eb` | `00d180469` | fotos corregidas, secundarias de BEL y rasgos en la escalera | no |
| v2.23.9 | 2026-11-24 | `13d10e555d5a9ec1dc9bebc3014fb88c2b1d61efb86f9f54a9407bf5a5a4d794` | `f00bd7d55` | forma 5 (posiciones secundarias y defectos) | no |
| v2.23.10 | 2026-11-24 | `02d45e2db43eea81cebfd6be2ec5ab23cc53877515e571d56e64bfdbe645758d` | `6d722d9f8` | secundarias de River y de los 9 equipos sin cargar | no |
| v2.23.11 | 2026-11-24 | `56985b8450af116e70e6d1f0d72a945e4a7880e30228c3753b50e63e8082bc27` | `ef872c5fe` | superparche de posiciones secundarias | no |
| v2.23.12 | 2026-11-24 | `b3196b8408077b7c8f399cda946503be93010c11e4193f2c726340ce88125aae` | `cc41c9599` | listas de OVR y rasgos del usuario (escalera) | no |
| v2.23.13 | 2026-11-24 | `36bb31121234957ab95289e2865d94ce8f8bf6bb0417c14ad7a0accdf2a2ec8d` | `27a67cbae` | lo que aceptó el usuario de la revisión | no |
| v2.24 | 2026-11-24 | `42475c70d5ed0b42837f76f49e856ab6e6e8e094c887a9ff54ec5ee27dec6757` | `a6a4598cb` | Platense (36 jugadores) | no |
| v2.24.1 | 2026-11-24 | `3537a48931f2a1c431f2a983b1339312d9d773e28d5ffbbb759a1a53dfd7c962` | `45d4d700b` | rasgos aceptados de Platense (Cuesta, Zapiola, Cozzani) | no |
| v2.24.2 | 2026-11-24 | `9e480a1f6a5a7622cde2b6c4d462b7ffa12c4c9d1fb6763f9e2e9ea397f21e27` | `339a1e445` | premios propios de la liga y OVR de Zapiola, Gauto y Merlini | no |
| v2.24.3 | 2026-11-24 | `4913d9fa62ca7741a800959ea457ffe4fb4a295088f24c929742f1214615b445` | `8645ad90f` | gala de premios (23, en inglés por ahora) | no |
| v2.24.4 | 2026-11-24 | `f07c820dec69d85afdcc6d17f7b09d01d79ff02d1dc764f050f136f429e79ce1` | `9a9cfe571` | gala de premios calibrada con una temporada simulada | no |
| v2.24.5 | 2026-11-24 | `143779a648c3c71ebe0c6db7941b3a82465a94b2ae82b6e90ab71aa82cab33d1` | `7f74dcd3b` | gala de premios calibrada con dos temporadas; archivo para importar los premios | no |
| v2.24.6 | 2026-11-24 | `417fba2da3e903bf6aca8adc8bbe986a63f6401320cc510f2ef2e90653e19c11` | `06109b255` | premios calibrados con la liga exportada del usuario (dos temporadas) | no |
| v2.24.7 | 2026-11-24 | `135bef58bec4fae119b2b6ecaabe372e65f021019c3dcc8e91e3dc2d7f09858f` | `74c6b94d8` | fotos de Platense, cambios del usuario en el juego (Gauto, Merlini, camisetas, premios) y traspaso | no |
| v2.25 | 2026-11-25 | `4fde5fa538e141c09d798e705b8bc1777c0a3e966c6577731e15a073f4ef4904` | `f977e70b0` | Defensa y Justicia (29 jugadores) | no |
| v2.26 | 2026-11-25 | `0db1a22adf21f4416b8ae685a73419e683998da07870887c3e89dbc633b1c242` | `43c6a1698` | Banfield (30 jugadores) | no |
| v2.26.1 | 2026-11-25 | `2c31557b6ff0102ffd316e15f571799a66c0d2f98ab29bd535474ea8f8fcf6be` | `7ef78a21c` | segunda revisión de OVR de Defensa y Banfield | no |
| v2.26.2 | 2026-11-25 | `7d33e2f17d7140f5edabac7e57ff5a78cfc3c61daca8cdb406017df8cd023973` | `b83156f42` | fotos de Defensa y Banfield y cambios del usuario en el juego | no |
| v2.27 | 2026-11-25 | `7247b28251ee80ef27780b8b5cc96faae038f033727562a87f4d3ca47850f9a2` | `9e4bb98b3` | Tigre (30 jugadores) | no |
| v2.27.1 | 2026-11-25 | `580e7b7e9f5f0002c109cbb6f80d97095e38b98961cbbab5823c48b218b649c7` | `d91215f1f` | revisión general de OVR de los 25 planteles | no |
| v2.27.2 | 2026-11-25 | `e24efe51b8fa0e0fbb88a48bf461872e3542b4fb3e6f61171789c63cf2cae81b` | `86c091c08` | juveniles sin la regla de valor y revisión de defensores | no |
| v2.27.3 | 2026-11-25 | `cca1b96cce5ff47c57715f4fb99427527a9717103f5ca12090734c2a70e327f0` | `8b8458a92` | listas de Sofascore por puesto del usuario | no |
| v2.27.4 | 2026-11-25 | `4545e760fac61a66963ecee40054e9987c338c83436791c34b1843569788d4a4` | `13e6e37c2` | decisiones del usuario sobre los cambios de OVR | no |
| v2.27.5 | 2026-11-25 | `3d0b436019a84eb4116cef4a8f89ab0424782f0920766b1ad956fec575903e74` | `adead02ef` | rasgo llegada, top 3 +1 y método nuevo de juveniles | no |
| v2.27.6 | 2026-11-25 | `6b8c1ded37d4c69264d4884412766992262339e998e7ad12da4ed6b9ed77c32e` | `7cddcaf5f` | llegada en 14 jugadores, ratings a mano liberados y Flores 68 | no |
| v2.27.7 | 2026-11-26 | `d49be76685177b6e8741fc68c6f75ef765139fdbb6c802a541db82cecf91f644` | `1647d05a0` | liga del usuario (fotos de Tigre, 12 OVR y nombres de premios) | no |
| v2.27.8 | 2026-11-26 | `d6b2053dad13dac91dd75e463785bb16d6bcd103511760104b9385176b5be552` | `3f58676cc` | draft generado +8 y descuento de los juveniles de 17 | no |
| v2.27.9 | 2026-11-26 | `adaf38f92d7e7d0e05f931bfbbc33e555619696a67369e9fb3726fdea7f44ec8` | `5c347e7fc` | draft generado +12 y Baroni 41 | no |
| v2.27.10 | 2026-11-26 | `fa826772c4ee47547b10812bb6806aae1cac3d6d46958bdaa4345ab7d1c5d4e3` | `f333198c6` | umbral del Salón de la Fama (hofFactor 0,5) | no |
| v2.27.11 | 2026-11-26 | `52e7547659fc1fdb9796e7f423c17d5fd1b99fceee0622a31b01c0899493dd20` | `f0a6e1317` | lesiones en inglés | no |
| v2.27.12 | 2026-11-26 | `633aa383ec639fdd476908daad1b508e302dcbcd60a8be74e2d1dad31f5cd68b` | `f85e27ac1` | nombres oficiales de 16 clubes (equipos.csv) | no |
| v2.27.13 | 2026-11-28 | `35655d24290433d511287c537ed362048205879ec96ba4444cca0567cb9811f9` | `3ed436538` | Barbi y Andrada con la forma del archivo; gambeta a Andrada | no |
| v2.28 | 2026-11-28 | `82f7f53df459c79dd8c53feb9ebabf8328564b595ab71b4356be1b626317d211` | `bf3426cfa` | Sarmiento (32 jugadores) | no |
| v2.28.1 | 2026-11-28 | `2b9e3bf028cb5bc85ac58a4e2caed93c0ca5c622a96bfe46098f96af263a2476` | `b78b2e578` | segunda revisión de OVR de Sarmiento (9 cambios) | no |
| v2.29 | 2026-11-28 | `14d412fe74e43a966be1034a903952a15949b332ddb900c1abcd2d257286ba72` | `d1fe521d8` | Aldosivi (32 jugadores), Arboleda 44 y revisión hacia atrás de Rolón y R. Márquez | no |
| v2.29.1 | 2026-11-28 | `e2ec23576031b71aed1db43b0da78816bebe0123e9f262233875d6af6f1de5ee` | `1515ca2ed` | segunda revisión de OVR de Aldosivi (3 cambios) y los que se van en enero | no |
| v2.29.2 | 2026-11-28 | `77d2f21ca4eedcd10f7e35dd870d75016fbcb2fbdc30531761fcf0d86133fdf7` | `a5770caf8` | respuestas del usuario: Werner 48, Pombo 58, "faltero" a Martín García | no |
| v2.30 | 2026-11-29 | `a23bb1817d02fbd9d3b51e17d701afe34e44dc9687e2d3e9108f57553de4fd36` | `3de4d8b3b` | Atlético Tucumán (31 jugadores); Paredes 80 y "sin aire+", Lázaro 62 y "veloz", "achique" a Beltrán | no |
| v2.30.1 | 2026-11-29 | `fa78f4a695b7f982fae14ba6e85e47e0b97a1c504e3d61b762eec3eb526d3eab` | `8648d1367` | segunda revisión de OVR de Atlético Tucumán (4 cambios) | no |
| v2.30.2 | 2026-11-29 | `d8adb9ae2c5cf93e2f9cd68f75039144905518d5a7aa8fa05574d4be669eac84` | `2b1540770` | revisión general de rasgos (146 nuevos en 134 jugadores) y la Selección de Siria | no |
| v2.30.3 | 2026-11-29 | `fab5530ab4d36b956563b3818a444f803865be732b691c02a79ba0f4f903a754` | `ef6d79b3d` | listas de la escalera del usuario (Hesar 53, Elías 61, 12 jugadores con rasgos) y revisión general de OVR (8 cambios) | no |
| v2.30.4 | 2026-11-29 | `60119c6f440434051690306cd033fdd0e7d5f8661e0ff9908d57d95dee6e962d` | `293231fa9` | respuesta del usuario a la revisión de OVR: Ham 53 | no |
| v2.30.5 | 2026-11-30 | `a39752b684070ec0c7f898520577aba5184cf45981a2b8dcabf9aaced433219d` | `331500350` | seis clubes más del interior (GPJ, VCU, ESC, ALI, PAR, AJM), inactivos | no |
| v2.30.6 | 2026-11-30 | `7494426e8e33502e7206db684cff44fa79c85486a8aae0c37f731ca47e666749` | `c00024640` | liga del usuario: datos de los seis clubes del interior, CBL "Warriors" y 6 camisetas | no |
| v2.30.7 | 2026-11-30 | `b414194b73e5af97fe24476e5138255f4d268fab48f03e878933eb0f6df7bc94` | `fdf3790d4` | sin número los 23 a los que el juego les había puesto camiseta (el juego los sortea al cargar) | no |
| v2.30.8 | 2026-11-30 | `919449c217673f7e08e0b5d50fcc3aff544614df3f71ab6b6cdfe943c5dd5704` | `2d4155704` | configuración de la liga del usuario: Salón de la Fama 0,46, traspasos IA ×1,15, expansión automática | no |
| v2.30.9 | 2026-11-30 | `37835d62de847e2b47a43d587fe5c23af0740beffb224e7dffc6c7a4ad448a8e` | `d793e849f` | expansión automática apagada (el juego no usa los clubes inactivos) | no |
| v2.30.10 | 2026-11-30 | `70ec247714fd129e4e2ce0ea70b57b05e392c34c60f47d264f4ef1047c5ea982` | `c17d96be2` | ascensos y descensos programados: al terminar 2026 bajan ERC y ALD, sube GOD (en una fase que el juego no procesa: no anduvo) | no |
| v2.30.11 | 2026-11-30 | `2de74b3eaa4cf147fc20b8e52d951be2c88142c87e48cc02254af04ec7765db7` | `a633c8c64` | ascensos y descensos en la fase del sorteo del draft (la que procesa el juego) | no |
| v2.30.12 | 2026-11-30 | `1f5ce038229f62ad96a262209b7f97cd38fd78cd9bb84e019dc76946ebb7ea2b` | `617ff0c95` | Colón, segundo ascenso provisorio (2027) | no |
| v2.31 | 2026-11-30 | `05ac2cb7520ef95ab076121158cb06a5cb01e37d6ce9f5c6889547c280c34507` | `5a2185a92` | Central Córdoba (31 jugadores) | no |
| v2.32 | 2026-11-30 | `cacd07262f891a0aed03a8420276ee373bba5f8d851234fb49afb6bc66c7ead1` | `3ace2c2a7` | Gimnasia de Mendoza (31 jugadores): los 30 equipos cargados; Linares 49 || no |
| v2.32.1 | 2026-11-30 | `51f35ce3fa4019745219457f6244714e09306824936ad12771f0e7adb093da28` | `c36e8a295` | respuestas del usuario y segunda revisión de CCO y GEM (7 cambios) || no |
| v2.32.2 | 2026-11-30 | `3e1523c594ef21382b452ad23f13ef0f5b33a1e37ffad925c668695b07ca3c82` | `195b87a6` | montones: regla de unos 30 por valor y 28 cambios de un punto || no |
| v2.32.3 | 2026-11-30 | `6357554da9832fc8ab16654f6d844f88822c378424d33f2d8f1bf14694da27f7` | `c5f0dd0c` | los que estaban a 4 o más del modelo: 24 cambios (suplentes sin minutos muy abajo, 4 de RIE); propuesta Céliz 52 || no |
| v2.32.4 | 2026-11-30 | `7f4bc3e179061cf875e2a97617740abf16e485222ef3fd0fcd4887aabe14c1a3` | `7c2df659` | el usuario acepta todo: Céliz (RIE) 50 → 52 || no |
| v2.32.5 | 2026-11-30 | `5856ded6a0bc3b78b08b992838e9698ef0a99ec0ed98c3580f0f0ee00035141a` | `847f8689` | camadas de draft 2056-2076 (1470 prospectos, mismas reglas) || no |
| v2.32.6 | 2026-11-30 | `58db5d8fe0de2f6474a1ebc8ae53f4039f86df94bf41bdc93c45cf7c0ec31c02` | `484c38b3` | fotos de SAR, ALD, ATU, CCO y GEM (151); 43 libres con números de 2026; Lomónaco fuera | no |
| v2.32.7 | 2026-11-30 | `ccb31879c3670e64ffe48a92f5a33297fc7a3ae4aaf1e47b734228b3a26311b1` | `bc99481b` | 17 de la Sub-17 como juveniles reales; camada 2026 de 70 | no |
| v2.32.8 | 2026-11-30 | `9b4a6a554bb585faa2549fbefbb54cfe147874628bf7677aa572271f47caf5ed` | `f7a633a0` | alturas en pulgadas enteras (se veían con decimales) | no |
| v2.32.9 | 2026-11-30 | `b1ff63007f9d19e0b6edb9d04cc0b465b959be20039335927241dba0dede503c` | `82d79491` | 11 libres de la planilla (por el nivel del club); Andujar y Pérez retirados con su carrera; Batalla fuera | no |
| v2.32.10 | 2026-11-30 | `f52b3cf74f0fad4c32cf466aa242c80eaa4e27da2aaaf347100f1905c3b2b012` | `1d37ad44` | segunda tanda de la planilla (8: 6 libres y Romero y Lema retirados con su carrera); Vegetti 63 → 60; De la Vega lesionado | no |
| v2.32.11 | 2026-12-01 | `22032d0ae1388ad99ad4162400a42d50be5e90db395b35bad27ee25330684da3` | `b2ce8b57` | fotos de CCO (planteles 870 de 870) y de 19 libres y retirados de la planilla; 4 OVR del usuario en el juego | no |
| v2.33.0 | 2026-12-01 | `5dab6b515b4fd2d325c44ba04e7ac8645f5fc7d09b6168ef932556561eb8b76e` | `e3319558` | tercera tanda de libres (Hezze, Barreto) y College de 47 libres por su club de draft | no |
| v2.34.0 | 2026-12-01 | `a28bc47d43dc3cbcc0b3c6f89489edf0fdb0d3b6b5bc7b4d7fbb3ccc4d4ac709` | `2f037568` | escala abierta (17 a 81: Paredes 81, Di María 79); tope blando de 115 M e impuesto al lujo desde 130 M (×1,5) | no |
| v2.34.1 | 2026-12-01 | `0133e0ccf6a18f251bdde652c8afc2c6397a2221328ee47f83187f4d42c2752b` | `469254f7` | cuarta tanda de la planilla de libres (Mac Allister 69, Pavón 67, Benavídez 65, Andrada 62, Langoni 60, Valdez 55, Chaves 55, Hauche 54, Pratto 50, Gattoni 48; E. Fernández fuera; Boselli retirado con su carrera); Lencioni 66 | no |
| v2.34.2 | 2026-12-01 | `8ec6509d8912dc7f5a91589e872c105fb09ec180fc4e8b241bd169f294f87e30` | `39b18e28` | Solari 69, Gondou 61 y Servetto 49 (planilla de libres); los libres valorados en la escalera (equipo LIB, con rasgos) | no |
| v2.34.3 | 2026-12-01 | `468566e8a16add674d2a0599264d60d99d48d295a3aadf37d1f091878fcd7613` | `46432c71` | títulos históricos: 53 temporadas con campeón y subcampeón (lista del usuario, 1931-2024); control nuevo en la auditoría | no |
| v2.34.4 | 2026-12-01 | `9239b029d159297416b4d499a57f7c4f92da6a61c26a5b05c325ab98a837aef3` | `2c2e4242` | lista de libres del usuario (Solari 68, R. Sosa 67, rasgos de 18); Ditta 67, Piovi 64, Villalba 61, Cano 58, Centurión 50, Funes Mori 49, Rojas 48; páginas de temporada históricas y tabla de 1932 | no |
| v2.34.5 | 2026-12-01 | `744fba0cbe67f8b6e45083292fbd11552167e488ca4cf45bb72901296da25b8e` | `40fd3eaa` | Carlos Sánchez, Gustavo Bou, Aued y Luis Miguel Rodríguez retirados con su carrera (anillos de Racing 2014 para Aued y Bou); notas de 1932; 2014 = Racing (también la 2013/14) | no |
| v2.34.6 | 2026-12-01 | `634c800a2a824b177b55658a136b32a38784acb211412d3ae8bbeb855af0c512` | `273ddca2` | progresión de OVR de los 9 retirados (una fila de ratings por temporada; OVR del retirado = el de su última temporada; arqueros con tope de 70; Sofascore de Andujar y Romero) | no |
| v2.34.7 | 2026-12-01 | `442c7b72ca44d3560a14343ff3e1dd416ccf7ac3934588f0ea6baa8fffbea21b` | `c1a8fe60` | 1936 con dos torneos y la final de campeones (River); mejores años del usuario en la progresión de los retirados y sus últimas temporadas (Rodríguez, retiro 2026); rasgos de 5 libres || no |
| v2.34.8 | 2026-12-01 | `85c3009d5bc6399fc73d5515289ff906a4521424115d0f39e7f592a834c9211e` | `62bae59c` | tablas de 1932 a 1966 (planilla del usuario, 35 tablas con local y visitante; puntos descontados de Banfield 1941, Racing 1948 y River 1958); sin notas en las filas de temporada || no |
| v2.34.9 | 2026-12-01 | `fe18d781294c087cfd3633bd36446f67ae99bea4fdbcc2a6c8d9089dad9ba177` | `b7fac993` | séptima tanda de la planilla de libres (J. M. López 74, Calleri 70, Carbonero 68, Javier Báez 61, Zapelli 59, E. Díaz 57, Luján 57, Mura 56, Cazares 54, G. Acosta 49, Miranda 42; Garcés fuera) || no |
| v2.34.10 | 2026-12-01 | `743f741634eeeeddad33d87c1d20ede978623bdb6169b720166cbdeecb420702` | `274c48c1` | respuestas de la tanda 7 (Báez 62, Carbonero 67, Luján 58, E. Díaz 59, Cazares lesionado 16 partidos); Lautaro Acosta retirado con su carrera (pico 67, final 44, anillo 2016); camiseta de los libres ("numero"); tabla de la Primera Nacional 2026 || no |
| v2.34.11 | 2026-12-01 | `6105bc9672fb5256163ebfabea9f0fee02c01edf8de35102da3ffb2aa24ec3b7` | `aa223a64` | una final por temporada histórica (playoffs de una ronda antes de 2026; 1936 real, 53 con resultado inventado), para el analizador del usuario || no |
| v2.34.12 | 2026-12-01 | `ed6c0711228f693bb5508c93962d05827383b759f986d0641d75c536b17d8f0c` | `98aa1d18` | cara a cara 1932-1966 (9209 partidos de liga de los anuarios, controlados contra las tablas) y finales reales de 1932 y 1951 || no |
| v2.35 | 2026-12-02 | `e663ef9be4eba3e71bf71358556c51f67725d0c1da63b93508c732648c97740c` | `c0abf86a` | escala de conversión de goles a puntos (fase 3, opción C): cara a cara 1932-1966 y finales en puntos, carreras de los 10 retirados con minutos, puntos y asistencias || no |
| v3.0 | 2026-12-02 | `6c25ec067dad4e63091da33e4b562c05815a6779624034819319262e2b770e0f` | `c9c5551c` | fase 3: carrera completa de los 10 retirados (todas las columnas del juego menos los récords de un partido, con gemelos de las ligas simuladas), asistencias por ranking, minutos y titularidades del modelo | no |
| v3.1 | 2026-12-02 | `9a701d05d257640fd199a517071944d0a845ed0d8aaddd826f8eaf1146c0fc52` | `ab6301f4` | tablas, partidos y cara a cara de 1967-1989 (anuarios del usuario), llaves de playoffs de 8 clubes en 1967-1985 (final entre los campeones del Metropolitano y del Nacional), 3 puntos en 1989 | no |
| v3.2 | 2026-12-02 | `35e4d8f93460abf6cf49a81a5ab79c9d6fa3265d6cb6dc3d9b908c0173d70bf6` | `bc8986e8` | los 29 clubes históricos que creó el usuario (tablas y cara a cara de 1967-1989), cruces de ida y vuelta con el promedio de sus partidos (no sumados), techo de carrera +2 % (cada gol 59,82) | no |
| v3.2.1 | 2026-12-02 | `790bfdebe7cfd404f3b04b0d72bca27853829e4ced19a4c13e8241b7d8e858c0` | `ca98380c` | Paredes 80 y Di María 78 (pedido del usuario; estaban en 81 y 79) | no |
| v3.3 | 2026-12-02 | `c8ea2f3f04f285428ff1de8f9046fa7e685eec141261adcd063721519a051713` | `f563e8a1` | primera tanda de históricos de los anuarios como retirados con carrera completa y OVR por temporada: Erico, Moreno, Labruna, Pedernera, Pontoni, Martino, Di Stéfano, Sanfilippo, Zárate, Salomón, Sosa, Pescia y Carrizo (nuevos) y Fillol (leyenda) | no |
| v3.3.1 | 2026-12-03 | `f6914a8b178ccbd6765935d11275768d5b7e89cc4960eb21fb6a08df3beb66c4` | `fa1fe773` | lista de la escalera del 03/12: Garro 69, Calleri 69 y Benavídez 64 (libres); rasgos de 20 retirados (los 13 históricos, Fillol y 8 de la planilla) | no |
| v3.3.2 | 2026-12-03 | `051afcc35fab64cfc2f8a32752f178ba0ea4d7cd96210a1d50669b0e1c739396` | `dcb1d9a9` | tanda 8 de libres (filas 62-76 de la planilla: 14 valorados y Bianchi retirado con su carrera), Carbonero 66 y Villagra 64 (pedido del usuario), las 510 titularidades del Pulga | no |
| v3.3.3 | 2026-12-03 | `1ce1fdc9aa9d4d58dcef93feafaf036d17cca0d136b14cc61b10564cbba0884e` | `f8179004` | cada gol vale un 7 % menos en las carreras convertidas (59,82 → 55,63; pedido del usuario: Erico 1938 de 67,7 a 62,9 puntos por partido); partidos ×43/34 como antes | no |
| v3.3.4 | 2026-12-04 | `7e088268ba11934d628e51033335fcf08979511be0a82165b6e308781e173ef1` | `6a4a1128` | tanda 9 de libres (filas 77-95: 15 valorados, Godín retirado con sus dos años en Vélez, Ponce y Tenaglia fuera); lo que el usuario cambió en el juego (fotos y país de libres, Leal 32, datos de los 14 históricos) | no |
| v3.3.5 | 2026-12-04 | `08db2d5a71282661d955264a267ab3015308445e727a004e4e3d2595590d9eb8` | `5156cd7` | tanda 1 de históricos sin "montaña rusa" y con el peso de los partidos de la carrera (aceptado por el usuario: "Acepto todo"); jerarquías de 1967-1989 aceptadas | no |
| v3.4 | 2026-12-04 | `3ba3fd9e22444d12a532ed472646c9a5bf4eedc67077afe8895c1191c897402d` | `b8c6ef0` | tanda 2 de históricos: las 10 leyendas de la base retiradas hasta 1990 (Passarella, Perfumo, Alonso, Gatti, Yazalde, Brindisi, Héctor y Néstor Scotta, Verón, Pastoriza) con carrera y OVR por temporada; con el tope de partidos, los goles en la misma proporción (8 carreras ya cargadas cambian sus puntos) | no |
| v3.5.0 | 2026-12-04 | `9e1515a20ecfedcff93d35ae5207d2c3128d110fc2d2af88d58ce9c725c3df24` | `7dbbe4a` | tanda 3 de históricos: los otros 9.666 jugadores de las planillas 1932-1989 como retirados con carrera y OVR por temporada, sin piso ni techo (pedido del usuario); homónimos separados por un hueco de 10 años; College y país por la procedencia; 38,6 MB | no |
| v3.5.1 | 2026-12-04 | `f059b1a33cba620f20c2e508cc840973f955edd3eb2c660cc7c5cb77382087c4` | `26b62c6` | POT en todas las temporadas de los retirados (el analizador del usuario veía 0) y piso suave de los históricos en 10 (los 577 de 0 a 9; cambian 1.664 temporadas de 1.426 jugadores) | no |
| v3.5.2 | 2026-12-04 | `c680c54b9480344c1ccc5028b12f5d59e251ecab7b62c7a4511abd630b8afa17` | `7be763d` | premios borrados para cargarlos a mano (los 1.180 de la base, copia en premios/borrados-v3.5.1.json; quedan anillos y Salón de la Fama); premios-a-mano.ts, premios-lista.ts y la página de premios por temporada || no |
| v3.5.3 | 2026-12-05 | `33f1ce879b30b9395afc0e881786a3d9c478827dade2fc0ad23a665f862ef936` | `f6bcb55` | College con los nombres de equipos.csv para todos (colleges.ts y colleges.json): 3.907 al nombre oficial de su club, 989 de clubes de afuera a una sola forma, 285 vacíos con el club de su draft; el draft no cambia | no |
| v3.5.4 | 2026-12-06 | `7ff6df2731cf61a71577e73d28b019d9085d50518704b8e25043f975a5170b87` | `46825c4` | punta −1 (Paredes 79, Di María 77, Montiel 75; lista del usuario del 06/12) y premios a mano de 1932 a 1954 (781, primera lista); premios-a-mano.ts pasa al final del armado (los históricos recién ahí tienen pid) | no |
| v3.5.5 | 2026-12-06 | `6539d9d9af2599b68a246e22458b089bed1a15ca9a436fd438b11b13b1808696` | `290600f` | 1943 sin FB y FMVP Sarlanga; gol −3 % (53,96); más azar en las carreras de los retirados (forma de los ratings por temporada, minutos, tiros libres); OVR de los históricos acordes a sus premios (premios-valores.ts: 291 temporadas premiadas y 434 de al lado) y Playmaker primero en asistencias por partido; revisión de los premios 1932-1954 | no |
| v3.5.6 | 2026-12-06 | `6b4637a7992b10a18b192d20bce4b77b58591b145cef8733a6a508d29059be69` | `1fc0bd9` | asistencias de los históricos con los pases de gol reales (1932-1966) y estimadas por puesto y goles (1967-1989); 8 Playmaker al que más pases dio, DPOY 1943 Luis Antonio Ferreyra y TOTS-A 1953 Raúl Francisco Gutiérrez; puestos del usuario (Seoane PG, Sastre SG, Di Stéfano PG, Villa G); premios como empujones y frenos, no pisos (858 temporadas movidas) | no |
| v3.5.7 | 2026-12-06 | `ab68c5e132a1bc10e64963504a14f405e1cbebd67be9f260abd11c082da67f12` | `b0c0197` | premios a mano de 1955 a 1966 (413, lista del usuario del 06/12); sin frenos para las leyendas y un año con premio no baja por estar al lado de un freno (premios-valores.ts); revisión de 1955-1966 y propuesta de reparto por club de los equipos ideales | no |
| v3.5.8 | 2026-12-06 | `5b2f5c4c2495d475aa9671bf98e120ab91201ef7575ca51d3b7e647dd519b5d4` | `9b71ba8` | puesto de cada histórico en cada temporada (archivo del proyecto "Anuarios": puestos-temporada.py → historicos/puestos-por-temporada.json; Pedernera falso nueve, Di Stéfano 9 en River y Huracán; un premio de un puesto manda sobre el puesto de ese año); 8 correcciones de premios (Reynoso 1959, reparto por club de los equipos ideales, 3 All-Rookie que ya habían jugado) | no |
| v3.5.9 | 2026-12-06 | `3c594f02911736541ead2a64f76548ea1bc3d833341c3853718958fa2d485ed3` | `59ccaf8` | países de los históricos en inglés (Brazil, Peru, Spain, Italy, Mexico, France: el juego no muestra la bandera con el nombre en español); los cuatro Miguel Ángel Rodríguez separados (RIV-BOC-FCO-PLA, INS con CAR 1978, AJA, GEM-INR-CAE; los nuevos al final de la tanda, sin mover el pid de nadie); revisión objetiva de los premios 1932-1966 (premios-objetivos.py: 122 de 1.048 cambian) | no |
| v3.5.10 | 2026-12-06 | `848e332c00f5ac302f673897d70d65456f44e113dec17ad7215c5c2aeb8d027b` | `ae4fe49` | homónimos separados (decisión del usuario): Raúl Martínez, Antonio Ángel Martínez, Francisco Rodríguez y Miguel Ángel López son dos; Jorge Domínguez tres (con Jorge Antonio EBA y Jorge Carlos BOC) y Roberto Rodríguez cuatro (QUI, CHA, FCO/GIM, EST/HUR/RAC); Oscar Más y Juan José Negri, uno. 9 jugadores nuevos al final de la tanda (pid 16603-16611), sin mover el de nadie. All-Rookie 1938: Roberto Rodríguez (CHA) por Stagi, con la revisión objetiva || no |
| v3.5.11 | 2026-12-06 | `1aeff22603e06026d39c50c1780fe3b539445b43c1b06270e9d00f08a493c5e3` | `5969c066` | lista de retoques de premios 1932-1966 del usuario (67 lugares, encima de las 26 de la lista mundial de BigSoccer); All-Rookie 1941 solo debutantes estrictos (Waldino Aguirre y José Valle por Barrios y Cadilla); premios-objetivos.py: debutante = primera temporada en la liga; revisión objetiva de la lista: 38 dudas sin aplicar | no |
| v3.5.12 | 2026-12-06 | `fd9f9cfc5e7919478ca0191373fc1532fb4f043fc87c1cf876103aae2a1126a3` | `8212d0f0` | DPOY 1932-1966 decididos por el usuario (17 nuevos: laterales, medios y arqueros, Carrizo cinco veces) con coherencia: el DPOY es el mejor de su puesto (Golden Glove, CB, MID o FB) y va en el TOTS-D; FMVP = BDO si el BDO es del campeón (1936 Moreno, 1947 Di Stéfano, 1952 Loustau); 7 dudas aceptadas (BDO 1944 y 1945 Labruna, 1947 Di Stéfano...) y 6 de las 31 restantes; 54 + 7 premios | no |
| v3.5.13 | 2026-12-06 | `bb65335ea24d68c5a565aceb5a8faca3fb0f22b997e34902d4f8eced60d1b39f` | `3a911e7f` | correcciones del usuario: antes de 1962 los laterales y medios cuentan como MID (MID 1943 Sosa, 1949 Yacono, 1957 Mantegari); Rattin al TOTS-M en 1964 y 1965 (Simeone y Silvero vuelven al TOTS-D); FMVP 1936 Bernabé Ferreyra; fórmula del GOAT propia y pareja entre puestos (premios, títulos y titularidades) | no |
| v3.5.14 | 2026-12-06 | `c3ab5eb4624097aa2db7383bb9a4fa24df577cba1aad038bafa7e9e57c5f1ecd` | `54b8a5ea` | puntos de las temporadas cortas (goles "efectivos": 1 partido, máximo 162 → 42 puntos) y base por partido variable (Carrizo deja de tener 2,7 fijo); nombres cortos de premios sin espacios ni guiones (GoldenBoot, PlaymakerAward, GoldenGlove, TOTSD, TOTSM, TOTSA, AllRookie); GOAT con 38 variables, max, min y potencia (premios/goat-2026-12-06.md) | no |
| v3.5.15 | 2026-12-06 | `fed2614035b78a989cc4a130e7e69ad1093f817d7f67badea8e3d7738c0ef724` | `67e7f7d0` | los arqueros fuera del TOTS-D (el usuario: "los arqueros no forman parte del TOTS-D"): vuelven Valussi 1938, Huss 1953, Alfredo Ricardo Pérez 1954, Mousegne 1956, Etchegaray 1960 y Varacka 1963; Bello y Carrizo conservan DPOY y Golden Glove; el armado se frena si un arquero queda en un equipo ideal | no |
| v3.5.16 | 2026-12-07 | `89c62328da9e18c5b457fe33d4cab3d882a69c4e4af6b604629e23676e7456b0` | `fec39cd0` | premios 1967-1989 a mano (lista del usuario sobre la propuesta por algoritmo, con LMVP 1967-1985 y FMVP 1986-1989; 778 premios: 1.972 en 58 temporadas) y los 59 lugares que dejó para las leyendas sin cargar, como en la propuesta; tanda 4 de históricos: las 23 leyendas de la base que siguieron después de 1990, con su carrera de los anuarios hasta 1989 (Rubén Da Silva no jugó en Primera hasta 1989); Pedro Alexis González (antes "Alexi", el mismo azar); revisión de la lista en premios/revision-lista-1967-1989-2026-12-07.md | no |
| v3.5.17 | 2026-12-07 | `f1507f861512c0dcb75b504c021aa7470cdf1168cefde77de116a3fa24d29faf` | `d0f5fce0` | correcciones de premios del usuario (todo DPOY mediocampista al TOTS-M en 1932-1989, reparto 1974/1981/1984, Francescoli enganche en 1986, los 26 que no llegaron desde la página; 45 cambios); Malbernat lateral en todas sus temporadas; puesto oficial de los retirados = el de su carrera (puesto-oficial.ts: Juan José López SG); Salón de la Fama propio (130 miembros; los 32 de la base en salon-de-la-fama/salon-de-la-base-2023.md); números de camiseta por puesto (jerseyNumbers, camisetas.json); filtro por premio en la página de retirados | no |
| v3.5.18 | 2026-12-07 | `4db26e7b7dec6d6a0a4c215f6b642e979ee67480eaec8387c1499f15d715b76c` | `f9765e5b` | primera lista de la página de retirados (42 jugadores: fotos, nacimientos, muertes, alturas, pesos, College, draft, personalidad, 21 jerarquías y rasgos; 7 nombres corregidos; temporadas que faltaban de Carrizo, Méndez, Alfaro Moreno, Burruchaga y Paz; Perfumo con sus mejores años en 1966 y 1967; asistencias de Palma; hermanos Onega); Francescoli al TOTS-M 1985 por Gallego; Salón de la Fama con 133 | no |
| v3.5.19 | 2026-12-07 | `98a2a3fd882bfcf3f1de5dfd1bc23fb6535de9565f2acff3fa7b52d826ade85e` | `a1129f89` | segunda y tercera lista de la página de retirados (71 + 2: dorsales de BDO y DPOY, 20 nombres corregidos, jerarquías, Da Guia +3, padre e hijo Ferreyra y Sastre, Vasini y Díaz de Lecea); personalidad al azar para los de las listas sin una (13); Miguel Ángel López (1944) sin UNI 1970 y SMT 1971 (otro jugador, de 1950); BDO y LMVP 1983 Bochini; Más WNG 1965; los 19 LMVP de 1967-1985 pasan a FMVP; Bochini y Maradona con más asistencias; nombre y apellido editables en la página; control previo y armado que sigue desde el paso que falló; Salón de la Fama en pausa (139) | no |
| v3.6.0 | 2026-12-07 | `f628a61d3372cb931a90d832e28808db159d8d5d9255809c9d74404fc03a7530` | `4b47f79e` | el anuario de 1931, la primera temporada de la liga (el usuario: "Este es, oficialmente, el COMIENZO de la historia de la liga"): tabla y 306 partidos; 534 jugadores (335 que siguieron, con su temporada 1931; 199 nuevos en la tanda 5, al final: ningún pid cambia); puestos y pases de gol de 1931; ningún draft antes de 1931 (los 12 del usuario pasan a 1931); los BDO de 1940, 1985 y 1988 con el premio de su puesto (Paz al TOTS-A, Rossi al TOTS-M); armado en 49 segundos | no |
| v3.6.1 | 2026-12-07 | `9b796b041168bba9aa0016d5fb7696231bbe7cd05acb23cf0b1f671ae418e132` | `5747f9c8` | premios de 1931 (lista del usuario: BDO Zozaya, DPOY Fossa, Golden Glove Jorge Iribarren, equipos ideales...); Playmaker 1932 Morgada; BDO 1988 Alfaro; armado en 46 segundos | sí |
| v3.6.2 | 2026-12-07 | `5de1566da31bf02ce90b491a781ed702ba1a6ab45c46a4a05afd579803b5a813` | `a5fe5d61` | premios de 1931 completos, escritos a mano por el usuario (TOTS-A de 5, FMVP Varallo, N10 Scopelli, STR y Golden Boot Zozaya); 1932: MIP Naón y All-Rookie nuevo; la página de premios ya no pierde los nombres que no se eligieron de las sugerencias | sí |
| v3.6.3 | 2026-12-08 | `9b4628a114f6f62afaab47600036c68b74237b7896447b29189d2b488f5d9ba8` | `03f4d0ee` | todo lo de desde la v3.6.2: listas 4 a 7 de retirados y revisión de las fichas de los ganadores (BDO, DPOY, Golden Boot); jerarquía exacta; Comas y José Luis Rodríguez separados de un homónimo; CB 1931 Fossa y Playmaker 1983 Bochini; fórmula del GOAT nueva; asistencias de Alonso; goles de 1984 de Hernández (VEL); minutos, rebotes, tapones, robos y asistencias de los históricos al nivel del motor; Estrellas (All-Star) de 1931-1989 | sí |
