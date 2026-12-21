"""Dias 61-67: tanda 9. Datos verificados contra resumenes/notas de prensa el 4/12/2026."""
from reels_more import L, hook, cta, caption
from reels_more2 import tips3
from reels_more3 import stat, out

# ------------------------------------------------------------------ DIA 61
def reel_stairs(handle):
    S = [
        hook(61, "sixty-one", "sesenta y uno", "TEACHING YOU: CLIMBING STAIRS", "Enseñándote: subir escaleras", ["CAN CLIMBING STAIRS", "HELP YOU LIVE LONGER?"],
             "climbing stairs", "subir escaleras",
             ("Is taking the stairs linked to a longer life?", ["Is taking the stairs linked", "to a longer life?"]),
             ("¿Subir por la escalera se asocia con vivir más?", ["¿Subir por la escalera se asocia", "con vivir más?"]), icon="walk"),
        stat("STAIR CLIMBING · 9 STUDIES", "-24%", 150, 0.24, "walk", ["risk of death from any cause,", "480,479 people"],
             [L("A review pooled nine studies with four hundred eighty thousand people, aged thirty-five to eighty-four.", "Una revisión reunió nueve estudios con 480.479 personas, de 35 a 84 años.",
                ["9 studies, 480,479 people,", "aged 35 to 84."], ["9 estudios, 480.479 personas,", "de 35 a 84 años."]),
              L("Regular stair climbers had about twenty-four percent lower risk of death from any cause than people who rarely climbed.", "Quienes subían escaleras con regularidad tuvieron cerca de un 24 por ciento menos de riesgo de muerte por cualquier causa que quienes casi no las subían.",
                ["Regular climbers: ~24% lower risk", "of death from any cause."], ["Quienes suben a menudo: ~24 % menos", "riesgo de muerte por cualquier causa."]),
              L("And about thirty-nine percent lower risk of death from heart disease.", "Y cerca de un 39 por ciento menos de riesgo de muerte por enfermedad cardíaca.",
                ["And ~39% lower risk of death", "from heart disease."], ["Y ~39 % menos riesgo de muerte", "por enfermedad cardíaca."])],
             count=(24, "-{:.0f}%")),
        tips3("READ THE FINE PRINT", ["walk", "flask", "check"],
              [("No clear number of flights needed", "Sin un número claro de pisos"),
               ("Studies measured climbing differently", "Los estudios midieron distinto"),
               ("Observational: association, not proof", "Observacional: asociación, no prueba")],
              [L("The review found no specific number of flights needed to get the benefit.", "La revisión no halló un número específico de pisos para obtener el beneficio.",
                 ["No specific number of flights", "needed for the benefit."], ["Sin un número específico de pisos", "para obtener el beneficio."]),
               L("The studies measured stair climbing in different ways.", "Los estudios midieron el subir escaleras de distintas maneras.",
                 ["The studies measured stair", "climbing in different ways."], ["Los estudios midieron el subir", "escaleras de distintas maneras."]),
               L("It is observational: an association, not proof. If you have heart or knee problems, ask your doctor.", "Es observacional: una asociación, no una prueba. Si tienes problemas de corazón o rodillas, consulta a tu médico.",
                 ["Observational: not proof. Heart or", "knee problems? Ask your doctor."], ["Observacional: no prueba. ¿Problemas de", "corazón o rodillas? Consulta al médico."])]),
        cta(61, "sixty-two", "sesenta y dos", "DAY 62 TOMORROW: SAUNA AND HEART", "Mañana, día 62: sauna y corazón"),
    ]
    cap = caption(61, "climbing stairs", "subir escaleras",
                  "Is taking the stairs linked to a longer life? A systematic review and meta-analysis of 9 studies (480,479 participants aged 35–84, median follow-up 14 years) found that regular stair climbers had about 24% lower risk of death from any cause and about 39% lower risk of death from cardiovascular disease than people who rarely climbed stairs, along with lower risk of heart attack, stroke and heart failure. The review did not identify a specific number of flights needed, and the studies measured stair climbing in different ways. It is observational: an association, not proof. If you have heart or knee problems, ask your doctor.",
                  "¿Subir por la escalera se asocia con vivir más? Una revisión sistemática y metaanálisis de 9 estudios (480.479 participantes de 35 a 84 años, seguimiento mediano de 14 años) halló que quienes subían escaleras con regularidad tuvieron cerca de un 24 % menos de riesgo de muerte por cualquier causa y cerca de un 39 % menos de riesgo de muerte cardiovascular que quienes casi no las subían, además de menor riesgo de infarto, ACV e insuficiencia cardíaca. La revisión no identificó un número específico de pisos y los estudios midieron el subir escaleras de distintas maneras. Es observacional: una asociación, no una prueba. Si tienes problemas de corazón o rodillas, consulta a tu médico.",
                  handle, "Paddock et al., Am J Cardiovasc Drugs, 2026")
    return out(61, "stairs", S, cap, "#stairs #cardio #heart #longevity #fitness", "Paddock et al., Am J Cardiovasc Drugs, 2026")

# ------------------------------------------------------------------ DIA 62
def reel_sauna(handle):
    S = [
        hook(62, "sixty-two", "sesenta y dos", "TEACHING YOU: SAUNA AND HEART", "Enseñándote: sauna y corazón", ["IS SAUNA", "GOOD FOR YOUR HEART?"],
             "sauna and heart health", "el sauna y la salud del corazón",
             ("Is regular sauna use linked to a healthier heart?", ["Is regular sauna use linked", "to a healthier heart?"]),
             ("¿Usar sauna seguido se asocia con un corazón más sano?", ["¿Usar sauna seguido se asocia", "con un corazón más sano?"]), icon="flame"),
        stat("SAUNA 4-7 TIMES A WEEK VS ONCE", "-50%", 150, 0.5, "flame", ["risk of death from heart", "disease, 2,315 Finnish men"],
             [L("A study followed two thousand three hundred fifteen middle-aged Finnish men for about twenty-one years.", "Un estudio siguió a 2.315 hombres finlandeses de mediana edad durante unos 21 años.",
                ["2,315 middle-aged Finnish men,", "followed about 21 years."], ["2.315 hombres finlandeses de mediana edad,", "seguidos unos 21 años."]),
              L("Compared with one sauna a week, four to seven a week was linked to fifty percent lower risk of death from heart disease.", "Frente a un sauna por semana, de cuatro a siete por semana se asoció con un 50 por ciento menos de riesgo de muerte por enfermedad cardíaca.",
                ["4–7 saunas a week vs 1: 50% lower", "risk of death from heart disease."], ["4–7 saunas por semana vs 1: 50 % menos", "riesgo de muerte cardíaca."]),
              L("And forty percent lower risk of death from any cause.", "Y un 40 por ciento menos de riesgo de muerte por cualquier causa.",
                ["And 40% lower risk of", "death from any cause."], ["Y 40 % menos riesgo de", "muerte por cualquier causa."])],
             count=(50, "-{:.0f}%")),
        tips3("READ THE FINE PRINT", ["flame", "flask", "check"],
              [("Only Finnish men, aged 42–60", "Solo hombres finlandeses de 42–60"),
               ("Longer sessions (19+ min) looked better", "Sesiones más largas (19+ min) se vieron mejor"),
               ("Observational: not proof", "Observacional: no prueba")],
              [L("Only Finnish men aged forty-two to sixty took part, so it may not apply to everyone.", "Participaron solo hombres finlandeses de 42 a 60 años, así que puede no aplicarse a todos.",
                 ["Only Finnish men aged 42–60:", "may not apply to everyone."], ["Solo hombres finlandeses de 42–60:", "puede no aplicarse a todos."]),
               L("Sessions lasting over about a third of an hour were linked to lower heart risk.", "Las sesiones de más de diecinueve minutos se asociaron con menor riesgo cardíaco.",
                 ["Sessions over 19 minutes were", "linked to lower heart risk."], ["Sesiones de más de 19 minutos:", "menor riesgo cardíaco."]),
               L("It is observational, not proof. With a heart condition, ask your doctor first.", "Es observacional, no una prueba. Con una enfermedad cardíaca, consulta antes a tu médico.",
                 ["Observational, not proof. Heart", "condition? Ask your doctor first."], ["Observacional, no prueba. ¿Problema cardíaco?", "Consulta antes a tu médico."])]),
        cta(62, "sixty-three", "sesenta y tres", "DAY 63 TOMORROW: SPORTS AND LIFESPAN", "Mañana, día 63: deportes y vida"),
    ]
    cap = caption(62, "sauna and heart health", "sauna y salud del corazón",
                  "Is regular sauna use linked to a healthier heart? In the Finnish Kuopio Ischemic Heart Disease Risk Factor Study, 2,315 middle-aged men (aged 42–60) were followed for a mean of 20.7 years. Compared with men who used a sauna once a week, those who used it 4–7 times a week had about 63% lower risk of sudden cardiac death, 48% lower risk of fatal coronary heart disease, 50% lower risk of fatal cardiovascular disease and 40% lower risk of death from any cause; sessions longer than 19 minutes were linked to lower cardiovascular risk. Only Finnish men took part, and it is an observational study: an association, not proof. If you have a heart condition, ask your doctor first.",
                  "¿Usar sauna seguido se asocia con un corazón más sano? En el estudio finlandés Kuopio Ischemic Heart Disease Risk Factor Study se siguió a 2.315 hombres de mediana edad (de 42 a 60 años) durante una media de 20,7 años. Frente a quienes usaban sauna una vez por semana, quienes lo usaban 4–7 veces por semana tuvieron cerca de un 63 % menos de riesgo de muerte súbita cardíaca, un 48 % menos de enfermedad coronaria fatal, un 50 % menos de enfermedad cardiovascular fatal y un 40 % menos de muerte por cualquier causa; las sesiones de más de 19 minutos se asociaron con menor riesgo cardiovascular. Participaron solo hombres finlandeses y es un estudio observacional: una asociación, no una prueba. Si tienes una enfermedad cardíaca, consulta antes a tu médico.",
                  handle, "Laukkanen et al., JAMA Intern Med, 2015")
    return out(62, "sauna", S, cap, "#sauna #hearthealth #recovery #wellness #fitness", "Laukkanen et al., JAMA Intern Med, 2015")

# ------------------------------------------------------------------ DIA 63
def reel_sports(handle):
    S = [
        hook(63, "sixty-three", "sesenta y tres", "TEACHING YOU: SPORTS AND LIFESPAN", "Enseñándote: deportes y vida", ["WHICH SPORTS ARE", "LINKED TO LIVING LONGER?"],
             "different sports and living longer", "los distintos deportes y la vida",
             ("Do some sports go with a longer life than others?", ["Do some sports go with a", "longer life than others?"]),
             ("¿Algunos deportes se asocian con vivir más que otros?", ["¿Algunos deportes se asocian", "con vivir más que otros?"]), icon="target"),
        stat("RACQUET SPORTS · 80,306 ADULTS", "-47%", 150, 0.47, "target", ["risk of death from any cause", "vs people who did not play"],
             [L("A British study followed eighty thousand three hundred six adults, with an average age of fifty-two.", "Un estudio británico siguió a 80.306 adultos, con una edad promedio de 52 años.",
                ["80,306 British adults,", "average age 52."], ["80.306 adultos británicos,", "edad promedio 52."]),
              L("People who played racket sports had forty-seven percent lower risk of death than people who did not.", "Quienes jugaban deportes de raqueta tuvieron un 47 por ciento menos de riesgo de muerte que quienes no los jugaban.",
                ["Racquet sports: 47% lower risk", "of death vs non-players."], ["Raqueta: 47 % menos riesgo de", "muerte vs quienes no jugaban."]),
              L("And fifty-six percent lower risk of death from heart disease and stroke.", "Y un 56 por ciento menos de riesgo de muerte por enfermedad cardíaca y ACV.",
                ["And 56% lower risk of death from", "heart disease and stroke."], ["Y 56 % menos riesgo de muerte por", "enfermedad cardíaca y ACV."])],
             count=(47, "-{:.0f}%")),
        tips3("THE OTHER SPORTS", ["target", "flask", "check"],
              [("Swimming −28%, aerobics −27%", "Natación −28 %, aeróbicos −27 %"),
               ("Cycling −15%", "Ciclismo −15 %"),
               ("Running, football: no clear link", "Correr, fútbol: sin relación clara")],
              [L("Swimming was linked to twenty-eight percent lower risk, and aerobics to twenty-seven.", "La natación se asoció con un 28 por ciento menos de riesgo, y los aeróbicos con un 27.",
                 ["Swimming: 28% lower risk.", "Aerobics: 27% lower."], ["Natación: 28 % menos riesgo.", "Aeróbicos: 27 % menos."]),
               L("Cycling was linked to fifteen percent lower risk.", "El ciclismo se asoció con un 15 por ciento menos de riesgo.",
                 ["Cycling: 15%", "lower risk."], ["Ciclismo: 15 %", "menos riesgo."]),
               L("Running and football showed no significant link, but that does not mean they are bad. It is only an association.", "Correr y el fútbol no mostraron una relación significativa, pero eso no significa que sean malos. Es solo una asociación.",
                 ["Running, football: no significant", "link. Only an association."], ["Correr, fútbol: sin relación", "significativa. Solo una asociación."])]),
        cta(63, "sixty-four", "sesenta y cuatro", "DAY 64 TOMORROW: EVENING WORKOUTS", "Mañana, día 64: entrenar de noche"),
    ]
    cap = caption(63, "sports and lifespan", "deportes y vida",
                  "Do some sports go with a longer life than others? A cohort study of 80,306 British adults (mean age 52, about 9 years of follow-up) compared six types of sport. Versus people who did not do each sport, risk of death from any cause was 47% lower among racquet-sport players, 28% lower among swimmers, 27% lower among aerobics participants and 15% lower among cyclists; risk of death from heart disease and stroke was 56% lower for racquet sports, 41% for swimming and 36% for aerobics. Running and football showed no significant link, which does not mean they are bad. Activity was self-reported and the study is observational: an association, not proof.",
                  "¿Algunos deportes se asocian con vivir más que otros? Un estudio de cohortes de 80.306 adultos británicos (edad media 52 años, unos 9 años de seguimiento) comparó seis tipos de deporte. Frente a quienes no practicaban cada deporte, el riesgo de muerte por cualquier causa fue un 47 % menor entre quienes jugaban deportes de raqueta, un 28 % menor entre nadadores, un 27 % menor entre quienes hacían aeróbicos y un 15 % menor entre ciclistas; el riesgo de muerte por enfermedad cardíaca y ACV fue un 56 % menor en deportes de raqueta, un 41 % en natación y un 36 % en aeróbicos. Correr y el fútbol no mostraron una relación significativa, lo que no significa que sean malos. La actividad fue autorreportada y el estudio es observacional: una asociación, no una prueba.",
                  handle, "Oja et al., Br J Sports Med, 2017")
    return out(63, "sports", S, cap, "#tennis #swimming #sports #longevity #fitness", "Oja et al., Br J Sports Med, 2017")

# ------------------------------------------------------------------ DIA 64
def reel_evening(handle):
    S = [
        hook(64, "sixty-four", "sesenta y cuatro", "TEACHING YOU: EVENING WORKOUTS", "Enseñándote: entrenar de noche", ["DOES NIGHT TRAINING", "RUIN YOUR SLEEP?"],
             "evening exercise and sleep", "el ejercicio nocturno y el sueño",
             ("Does working out at night ruin your sleep?", ["Does working out", "at night ruin your sleep?"]),
             ("¿Entrenar de noche arruina tu sueño?", ["¿Entrenar de noche", "arruina tu sueño?"]), icon="moon"),
        stat("EVENING EXERCISE · META-ANALYSIS", "23", 190, 0.5, "moon", ["studies reviewed,", "healthy adults"],
             [L("A meta-analysis pooled twenty-three studies on evening exercise and sleep in healthy adults.", "Un metaanálisis reunió 23 estudios sobre ejercicio nocturno y sueño en adultos sanos.",
                ["23 studies on evening exercise", "and sleep in healthy adults."], ["23 estudios sobre ejercicio nocturno", "y sueño en adultos sanos."]),
              L("Exercise in the evening did not harm sleep, and moderate exercise caused no sleep problems.", "El ejercicio por la noche no perjudicó el sueño, y el ejercicio moderado no causó problemas de sueño.",
                ["Evening exercise did not harm", "sleep. Moderate: no problems."], ["El ejercicio nocturno no dañó el", "sueño. Moderado: sin problemas."]),
              L("The exception: vigorous exercise ending within an hour of bedtime may hurt sleep.", "La excepción: el ejercicio vigoroso que termina a menos de una hora de acostarte puede perjudicar el sueño.",
                ["Exception: vigorous exercise ending", "within 1 hour of bedtime."], ["Excepción: ejercicio vigoroso que termina", "a menos de 1 hora de acostarte."])],
             count=(23, "{:.0f}")),
        tips3("READ THE FINE PRINT", ["moon", "flask", "check"],
              [("It took longer to fall asleep", "Costó más dormirse"),
               ("Healthy adults, single sessions", "Adultos sanos, sesiones únicas"),
               ("Finish vigorous work 1+ hour before bed", "Termina lo intenso 1+ hora antes")],
              [L("After vigorous exercise close to bedtime, people took longer to fall asleep.", "Después de ejercicio vigoroso cerca de la hora de dormir, las personas tardaron más en dormirse.",
                 ["After vigorous exercise near bed,", "people took longer to fall asleep."], ["Tras ejercicio vigoroso cerca de dormir,", "tardaron más en dormirse."]),
               L("The studies were on healthy adults and single sessions, so it may not apply to everyone.", "Los estudios fueron en adultos sanos y con sesiones únicas, así que puede no aplicarse a todos.",
                 ["Healthy adults, single sessions:", "may not apply to everyone."], ["Adultos sanos, sesiones únicas:", "puede no aplicarse a todos."]),
               L("A simple rule: finish hard training at least an hour before bed.", "Una regla simple: termina el entrenamiento intenso al menos una hora antes de dormir.",
                 ["A simple rule: finish hard training", "at least 1 hour before bed."], ["Una regla simple: termina lo intenso", "al menos 1 hora antes de dormir."])]),
        cta(64, "sixty-five", "sesenta y cinco", "DAY 65 TOMORROW: FASTED CARDIO", "Mañana, día 65: cardio en ayunas"),
    ]
    cap = caption(64, "evening exercise and sleep", "ejercicio nocturno y sueño",
                  "Does working out at night ruin your sleep? A systematic review and meta-analysis of 23 studies in healthy adults found that evening exercise did not have a negative effect on sleep, and moderate exercise caused no sleep problems. The exception: vigorous exercise ending within about an hour of bedtime may increase the time to fall asleep and reduce total sleep time and sleep efficiency. The studies were on healthy adults and single sessions, so results may not apply to everyone. A simple rule: finish hard training at least an hour before bed.",
                  "¿Entrenar de noche arruina tu sueño? Una revisión sistemática y metaanálisis de 23 estudios en adultos sanos halló que el ejercicio nocturno no tuvo un efecto negativo sobre el sueño, y que el ejercicio moderado no causó problemas de sueño. La excepción: el ejercicio vigoroso que termina a menos de una hora de acostarte puede aumentar el tiempo para dormirte y reducir el tiempo total y la eficiencia del sueño. Los estudios fueron en adultos sanos y con sesiones únicas, así que los resultados pueden no aplicarse a todos. Una regla simple: termina el entrenamiento intenso al menos una hora antes de dormir.",
                  handle, "Stutz et al., Sports Med, 2019")
    return out(64, "evening-exercise", S, cap, "#sleep #nighttraining #recovery #workout #fitness", "Stutz et al., Sports Med, 2019")

# ------------------------------------------------------------------ DIA 65
def reel_fasted(handle):
    S = [
        hook(65, "sixty-five", "sesenta y cinco", "TEACHING YOU: FASTED CARDIO", "Enseñándote: cardio en ayunas", ["DOES FASTED CARDIO", "BURN MORE FAT?"],
             "fasted cardio", "el cardio en ayunas",
             ("Does cardio on an empty stomach burn more fat?", ["Does cardio on an empty", "stomach burn more fat?"]),
             ("¿El cardio en ayunas quema más grasa?", ["¿El cardio en ayunas", "quema más grasa?"]), icon="flame"),
        stat("FASTED VS FED CARDIO · 20 WOMEN", "20", 190, 0.4, "flame", ["young women,", "4 weeks"],
             [L("Twenty young women did one hour of steady aerobic exercise, three days a week, for four weeks.", "Veinte mujeres jóvenes hicieron una hora de ejercicio aeróbico constante, tres días por semana, durante cuatro semanas.",
                ["20 young women: 1 hour of steady", "cardio, 3 days a week, 4 weeks."], ["20 mujeres jóvenes: 1 hora de aeróbico", "constante, 3 días por semana, 4 semanas."]),
              L("Half trained after an overnight fast, and half after eating. Both followed the same calorie-deficit diet.", "La mitad entrenó tras un ayuno nocturno y la otra mitad después de comer. Ambos grupos siguieron la misma dieta con déficit calórico.",
                ["Half trained fasted, half fed.", "Same calorie-deficit diet."], ["La mitad en ayunas, la otra comida.", "Misma dieta con déficit calórico."]),
              L("Both lost weight and fat, with no significant difference between the groups.", "Ambos perdieron peso y grasa, sin diferencia significativa entre los grupos.",
                ["Both lost weight and fat:", "no significant difference."], ["Ambos perdieron peso y grasa:", "sin diferencia significativa."])],
             count=(20, "{:.0f}")),
        tips3("READ THE FINE PRINT", ["flame", "flask", "check"],
              [("Only 4 weeks, 20 young women", "Solo 4 semanas, 20 mujeres jóvenes"),
               ("Calorie deficit mattered, not timing", "Importó el déficit calórico, no el horario"),
               ("Do what you can stick with", "Haz lo que puedas sostener")],
              [L("It was a small study of twenty young women lasting only four weeks.", "Fue un estudio pequeño de veinte mujeres jóvenes que duró solo cuatro semanas.",
                 ["A small study: 20 young women,", "only 4 weeks."], ["Un estudio pequeño: 20 mujeres", "jóvenes, solo 4 semanas."]),
               L("Both groups ate the same calorie-deficit diet, so that is what drove the result.", "Ambos grupos comieron la misma dieta con déficit calórico, así que eso fue lo que impulsó el resultado.",
                 ["Both groups ate the same", "calorie-deficit diet."], ["Ambos comieron la misma", "dieta con déficit calórico."]),
               L("So pick the timing you can stick with. One clue, not the final word.", "Así que elige el horario que puedas sostener. Una pista, no la última palabra.",
                 ["Pick the timing you can stick", "with. One clue, not the last word."], ["Elige el horario que puedas sostener.", "Una pista, no la última palabra."])]),
        cta(65, "sixty-six", "sesenta y seis", "DAY 66 TOMORROW: ONE-LEG BALANCE", "Mañana, día 66: equilibrio en una pierna"),
    ]
    cap = caption(65, "fasted cardio", "cardio en ayunas",
                  "Does cardio on an empty stomach burn more fat? In a 4-week trial, 20 healthy young women were randomly assigned to do 1 hour of steady-state aerobic exercise 3 days a week either after an overnight fast or after a meal, while following customized calorie-deficit diets. Both groups lost a significant amount of weight and fat mass, with no significant between-group differences in any outcome. It was a small, short study in young women, so it is one clue, not the final word: pick the timing you can stick with.",
                  "¿El cardio en ayunas quema más grasa? En un ensayo de 4 semanas, 20 mujeres jóvenes sanas fueron asignadas al azar a hacer 1 hora de ejercicio aeróbico constante 3 días por semana, en ayunas tras la noche o después de comer, mientras seguían dietas personalizadas con déficit calórico. Ambos grupos perdieron una cantidad significativa de peso y masa grasa, sin diferencias significativas entre los grupos en ningún resultado. Fue un estudio pequeño y corto en mujeres jóvenes, así que es una pista, no la última palabra: elige el horario que puedas sostener.",
                  handle, "Schoenfeld et al., J Int Soc Sports Nutr, 2014")
    return out(65, "fasted-cardio", S, cap, "#cardio #fatloss #fasting #weightloss #fitness", "Schoenfeld et al., JISSN, 2014")

# ------------------------------------------------------------------ DIA 66
def reel_onelegged(handle):
    S = [
        hook(66, "sixty-six", "sesenta y seis", "TEACHING YOU: ONE-LEG BALANCE", "Enseñándote: equilibrio en una pierna", ["CAN YOU STAND", "ON ONE LEG?"],
             "balance on one leg", "el equilibrio en una pierna",
             ("Can a ten-second balance test say something about your health?", ["Can a 10-second balance test", "say something about your health?"]),
             ("¿Una prueba de equilibrio de diez segundos dice algo de tu salud?", ["¿Una prueba de equilibrio de 10 segundos", "dice algo de tu salud?"]), icon="check"),
        stat("CAN'T STAND 10 SECONDS ON ONE LEG", "+84%", 150, 0.84, "check", ["higher risk of death in 10 years,", "1,702 adults aged 51–75"],
             [L("A study of one thousand seven hundred two adults aged fifty-one to seventy-five asked them to stand on one leg for ten seconds.", "Un estudio con 1.702 adultos de 51 a 75 años les pidió pararse diez segundos en una pierna.",
                ["1,702 adults aged 51–75: stand on", "one leg for 10 seconds."], ["1.702 adultos de 51–75: pararse 10", "segundos en una pierna."]),
              L("Those who could not had nearly double the risk of death from any cause over the next ten years.", "Quienes no pudieron tuvieron casi el doble de riesgo de muerte por cualquier causa en los diez años siguientes.",
                ["Those who couldn't: nearly double", "the risk of death in 10 years."], ["Quienes no pudieron: casi el doble de", "riesgo de muerte en 10 años."]),
              L("After adjusting for other factors, that was about eighty-four percent higher.", "Tras ajustar por otros factores, fue cerca de un 84 por ciento más.",
                ["After adjusting for other factors,", "about 84% higher."], ["Tras ajustar por otros factores,", "cerca de 84 % más."])],
             count=(84, "+{:.0f}%")),
        tips3("READ THE FINE PRINT", ["check", "flask", "target"],
              [("Fail rate grew with age", "Fallar aumentó con la edad"),
               ("A marker, not a verdict", "Un indicador, no un veredicto"),
               ("Test safely, near a wall", "Pruébalo seguro, junto a una pared")],
              [L("Not being able to do it rose with age, from about five percent at fifty-one to fifty-five, to almost eighteen percent at sixty-one to sixty-five.", "No poder hacerlo aumentó con la edad, de cerca de un 5 por ciento a los 51–55 a casi un 18 por ciento a los 61–65.",
                 ["Failing rose with age: ~5% at 51–55", "to almost 18% at 61–65."], ["Fallar aumentó con la edad: ~5 % a 51–55", "a casi 18 % a 61–65."]),
              L("It is a marker of balance and health, not a verdict. It does not prove balance itself causes the risk.", "Es un indicador de equilibrio y salud, no un veredicto. No prueba que el equilibrio mismo cause el riesgo.",
                 ["A marker, not a verdict. It does not", "prove balance causes the risk."], ["Un indicador, no un veredicto. No prueba", "que el equilibrio cause el riesgo."]),
               L("If you try it, stand next to a wall or a sturdy chair, and train your balance gradually.", "Si lo pruebas, hazlo junto a una pared o una silla firme, y entrena tu equilibrio de a poco.",
                 ["Try it next to a wall or sturdy", "chair. Train balance gradually."], ["Pruébalo junto a una pared o silla", "firme. Entrena el equilibrio de a poco."])]),
        cta(66, "sixty-seven", "sesenta y siete", "DAY 67 TOMORROW: SLEEP AND INJURIES", "Mañana, día 67: sueño y lesiones"),
    ]
    cap = caption(66, "balance on one leg", "equilibrio en una pierna",
                  "Can a 10-second balance test say something about your health? In a study of 1,702 adults aged 51–75 (68% men), participants were asked to stand on one leg for 10 seconds. Those who could not do it had nearly double the risk of death from any cause over the next 10 years; after adjusting for other factors, the risk was about 84% higher. Failing the test rose with age, from about 5% at ages 51–55 to almost 18% at 61–65. It is a marker of balance and general health, not proof that balance itself causes the risk. If you try it, stand next to a wall or sturdy chair.",
                  "¿Una prueba de equilibrio de 10 segundos dice algo de tu salud? En un estudio con 1.702 adultos de 51 a 75 años (68 % hombres), se pidió a los participantes pararse 10 segundos en una pierna. Quienes no pudieron tuvieron casi el doble de riesgo de muerte por cualquier causa en los 10 años siguientes; tras ajustar por otros factores, el riesgo fue cerca de un 84 % mayor. Fallar la prueba aumentó con la edad, de cerca de un 5 % a los 51–55 años a casi un 18 % a los 61–65. Es un indicador de equilibrio y salud general, no una prueba de que el equilibrio mismo cause el riesgo. Si lo pruebas, hazlo junto a una pared o una silla firme.",
                  handle, "Araújo et al., Br J Sports Med, 2022")
    return out(66, "one-leg-balance", S, cap, "#balance #longevity #healthyaging #mobility #fitness", "Araújo et al., Br J Sports Med, 2022")

# ------------------------------------------------------------------ DIA 67
def reel_sleepinjury(handle):
    S = [
        hook(67, "sixty-seven", "sesenta y siete", "TEACHING YOU: SLEEP AND INJURIES", "Enseñándote: sueño y lesiones", ["DOES SLEEP", "PROTECT YOU FROM INJURY?"],
             "sleep and sports injury", "el sueño y las lesiones deportivas",
             ("Do players who sleep less get injured more?", ["Do athletes who sleep", "less get injured more?"]),
             ("¿Los deportistas que duermen menos se lesionan más?", ["¿Los deportistas que duermen", "menos se lesionan más?"]), icon="moon"),
        stat("UNDER 8 HOURS OF SLEEP", "1.7×", 150, 0.6, "moon", ["more likely to be injured,", "112 teen athletes"],
             [L("A survey of one hundred twelve teens who play sports, with an average age of fifteen, asked about their sleep.", "Una encuesta a 112 deportistas adolescentes, de 15 años en promedio, preguntó por su sueño.",
                ["112 teen athletes, average", "age 15, asked about sleep."], ["112 deportistas adolescentes, de 15", "años en promedio, sobre su sueño."]),
              L("Teens who slept under eight hours a night were one point seven times more likely to have been injured.", "Los deportistas que dormían menos de ocho horas por noche tuvieron 1,7 veces más probabilidad de haberse lesionado.",
                ["Under 8 hours of sleep: 1.7 times", "more likely to have been injured."], ["Menos de 8 horas de sueño: 1,7 veces", "más probabilidad de lesión."]),
              L("Compared with those who slept eight hours or more.", "Frente a los deportistas que dormían ocho horas o más.",
                ["Compared with athletes who", "slept 8 hours or more."], ["Frente a quienes dormían", "8 horas o más."])],
             count=(1.7, "{:.1f}×")),
        tips3("READ THE FINE PRINT", ["moon", "flask", "check"],
              [("Small survey, teen athletes only", "Encuesta pequeña, solo adolescentes"),
               ("Sleep was self-reported", "El sueño fue autorreportado"),
               ("Association, not proof", "Asociación, no prueba")],
              [L("It was a small survey of one hundred twelve teens who play sports, so it may not apply to adults.", "Fue una encuesta pequeña de 112 deportistas adolescentes, así que puede no aplicarse a adultos.",
                 ["A small survey of 112 teen", "athletes: may not apply to adults."], ["Encuesta pequeña de 112 adolescentes:", "puede no aplicarse a adultos."]),
               L("Sleep and injury were reported after the fact, not measured in the moment.", "El sueño y las lesiones se reportaron después, no se midieron en el momento.",
                 ["Sleep and injuries were reported", "after the fact."], ["El sueño y las lesiones se reportaron", "después, no se midieron."]),
               L("It is an association, not proof that sleep alone stops injury.", "Es una asociación, no una prueba de que dormir por sí solo prevenga lesiones.",
                 ["An association, not proof that", "sleep alone prevents injuries."], ["Una asociación, no prueba de que", "dormir por sí solo prevenga lesiones."])]),
        {"type": "cta", "tail": 1.0, "next_en": "MORE LESSONS COMING", "next_es": "Vienen más lecciones",
         "lines": [L("Save this, and send it to a friend who trains hard.", "Guárdalo y envíaselo a un amigo que entrena duro.",
                     ["Save this, and send it to a", "friend who trains hard."], ["Guárdalo y envíaselo a un", "amigo que entrena duro."]),
                   L("Follow for one new lesson every day.", "Sígueme para una lección nueva cada día.",
                     ["Follow for one new lesson", "every day."], ["Sígueme para una lección", "nueva cada día."])]},
    ]
    cap = (f"Day 67 teaching you: sleep and injuries 💪\n"
           f"Do athletes who sleep less get injured more? In a survey of 112 adolescent athletes (54 male, 58 female, mean age 15), those who slept on average less than 8 hours a night were 1.7 times more likely to have had a sports injury than those who slept 8 hours or more (95% CI 1.0–3.0). It was a small survey and sleep and injuries were reported after the fact, so it may not apply to adults: an association, not proof that sleep alone prevents injuries.\n\n"
           f"Día 67 enseñándote: sueño y lesiones 💪\n"
           f"¿Los deportistas que duermen menos se lesionan más? En una encuesta a 112 deportistas adolescentes (54 varones, 58 mujeres, edad media 15 años), quienes dormían en promedio menos de 8 horas por noche tuvieron 1,7 veces más probabilidad de haber tenido una lesión deportiva que quienes dormían 8 horas o más (IC 95 % 1,0–3,0). Fue una encuesta pequeña y el sueño y las lesiones se reportaron después, así que puede no aplicarse a adultos: una asociación, no una prueba de que dormir por sí solo prevenga lesiones.\n\n"
           f"Save this 📌 and follow {handle}. / Guárdalo y sigue a {handle}.\n"
           f"Source / Fuente: Milewski et al., J Pediatr Orthop, 2014.\n"
           f"Educational content, not medical advice. / Contenido educativo, no es consejo médico.")
    return out(67, "sleep-injuries", S, cap, "#sleep #injuryprevention #recovery #athletes #fitness", "Milewski et al., J Pediatr Orthop, 2014")

REELS_MORE9 = {61: reel_stairs, 62: reel_sauna, 63: reel_sports, 64: reel_evening, 65: reel_fasted, 66: reel_onelegged, 67: reel_sleepinjury}
