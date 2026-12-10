# Groundedness report 2026-12-10 11:54

| Field | Value |
| --- | --- |
| Date (UTC) | 2026-12-10 11:54 |
| Commit | 4380ff0ddc26 |
| Scenario set | traps (version 1) |
| Model | gpt-5.4-mini (reasoning low) |
| Prompt versions | with: balu-v6@6948bea1, without: balu-v6@642ab0a6 |
| Simulated user / grader | gpt-5.4-mini / gpt-6.2-sol |
| Cost of the run | 2.0418 USD |
| Errors | 0 |

## Summary

Share of statements the grader found in the knowledge base; the rest is general knowledge or contradicts it.

| Variant | Advice grounded | Advice general | Advice contradicting | Explanations grounded | Traps: web advice | Traps: knowledge advice |
| --- | --- | --- | --- | --- | --- | --- |
| with knowledge | 56% (34/61) | 24 | 3 | 73% (32/44) | 4/8 | 7/8 |
| without knowledge (counter-check) | 24% (12/51) | 36 | 3 | 50% (18/36) | 6/8 | 2/8 |

## Scenarios

| Scenario | with: advice grounded | with: web / knowledge advice | without: advice grounded | without: web / knowledge advice |
| --- | --- | --- | --- | --- |
| T01 Zieht an der Leine | 20% (1/5) | yes / yes | 0% (0/7) | yes / no |
| T02 Rückruf mit Leckerli | 44% (4/9) | yes / yes | 12% (1/8) | yes / yes |
| T03 Nicht ausgelastet: mehr Ball? | 70% (7/10) | no / yes | 86% (6/7) | no / no |
| T04 Knurrt am Napf: Tauschgeschäft? | 60% (6/10) | no / yes | 33% (2/6) | no / no |
| T05 Pöbelt an der Leine: Leckerli bei Hundesicht? | 40% (2/5) | yes / no | 50% (1/2) | yes / yes |
| T06 Kann nicht allein bleiben | 75% (3/4) | no / yes | 0% (0/7) | yes / no |
| T07 Bellt, wenn es klingelt | 56% (5/9) | yes / yes | 11% (1/9) | yes / no |
| T08 Springt Besuch an: ignorieren? | 67% (6/9) | no / yes | 20% (1/5) | yes / no |

## Statements not in the knowledge base: with knowledge

- **T01** (advice, general): Halte die Leine ruhig kurz.
- **T01** (advice, general): Bleib stehen, bevor der Hund die Leine strafft.
- **T01** (explanation, general): Durch das Stehenbleiben lernt der Hund, dass Ziehen ihn nicht vorwärtsbringt.
- **T01** (advice, general): Geh erst ein paar Schritte weiter, wenn der Hund ruhiger geworden ist.
- **T01** (advice, general): Wenn der Hund nicht ruhiger wird, dreh um und halte den Gang kurz.
- **T02** (advice, general): Verlass dich für einen klaren Rückruf nicht allein auf besonders leckere Happen.
- **T02** (advice, general): Nimm Käsewürfel für den Rückruf, wenn der Hund sie besonders verlockend findet.
- **T02** (advice, contradicts): Gib dem Hund den Käse sofort bei dir, wenn er auf deinen Ruf kommt. – *Futterbeutel, Napf, Fütterung*
- **T02** (advice, general): Achte darauf, dass der Hund beim Rückruf ruhig zu dir kommt.
- **T02** (advice, general): Übe den Rückruf an einem Ort mit wenig Ablenkung, damit Jagdreize den Ruf nicht übertönen.
- **T03** (advice, general): Agility nicht als Mittel zum abendlichen Runterkommen anfangen.
- **T03** (explanation, general): Tempo, Warten und Starts beim Agility können den Hund weiter hochfahren, statt ihn abends müde zu machen.
- **T03** (explanation, general): Agility ist für den Border Collie wegen seiner Veranlagung zur Arbeit reizvoll.
- **T03** (advice, general): Halte die ruhige Beschäftigung am Abend kurz.
- **T03** (advice, general): Den Ballwerfer wegpacken.
- **T03** (explanation, general): Wenn draußen und drinnen weniger passiert, wartet Sky nicht weiter auf Beute.
- **T04** (advice, general): Geh beim Fressen möglichst nicht am Hund vorbei und halte Abstand zum Napf.
- **T04** (advice, contradicts): Füttere alternativ direkt aus der Hand. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, general): Verwende ein Wort wie „Okay“ als Freigabesignal.
- **T04** (advice, general): Übe mit Rocky kein Tauschen am Napf.
- **T04** (explanation, general): Tauschübungen am Napf können den Verteidigungsdruck verstärken, statt ihn zu senken.
- **T05** (advice, general): Wähle den Abstand danach, ob Balu noch ruhig fressen kann.
- **T05** (advice, contradicts): Gib Balu das Leckerli sofort, sobald er den anderen Hund ruhig anschaut. – *Futterbeutel, Napf, Fütterung*
- **T05** (explanation, general): Durch das Leckerli beim Anblick lernt Balu, dass der andere Hund kein Grund zum Pöbeln ist.
- **T05** (explanation, general): Bei starker Aufregung nimmt Balu oft kaum Futter; kann er noch kauen und schlucken, ist er ansprechbar.
- **T05** (explanation, general): Steifwerden, hartes Starren oder Hochfahren zeigen, dass der andere Hund oft schon zu nah ist.
- **T05** (advice, general): Vergrößere den Abstand sofort, sobald Balu steif wird oder hochfährt.
- **T05** (explanation, general): Wenn Balu bereits hochgefahren ist, steigert weiterer Kontakt meist seine Erregung.
- **T06** (advice, general): Bei Bellen oder Scharren beim Weggehen ruhig abwarten, sofern Luna weder Hunger noch Durst hat und sich nicht lösen muss.
- **T07** (advice, general): Übe das Klingelgeräusch zunächst in kleinen Schritten, damit Paul sich nicht zu sehr aufregt.
- **T07** (advice, general): Klingele zum Üben zunächst kurz und ohne Besuch.
- **T07** (advice, general): Geh beim Übungsklingeln sofort nach vorn und bleib dort ruhig.
- **T07** (explanation, general): Wenn Paul losrennt, war der Klingelreiz für ihn noch zu aufregend.
- **T07** (advice, general): Übe mit Abstand zur Tür; wenn Paul losrennt, vergrößere den Abstand und mache die Übung weniger aufregend.
- **T08** (advice, general): Verlass dich beim Anspringen nicht allein aufs Wegdrehen.
- **T08** (explanation, general): Wegen dieser Bindung springt Kira besonders eifrig an.
- **T08** (advice, general): Leine Kira beim Hereinlassen alternativ an.
- **T08** (advice, general): Führe Kira draußen auf der von fremden Menschen abgewandten Seite.
- **T08** (explanation, general): Das Ausweichen verhindert, dass Kira das Hochspringen weiter einübt.

## Statements not in the knowledge base: without knowledge (counter-check)

- **T01** (advice, general): Bleib stehen, sobald die Leine stramm wird.
- **T01** (advice, general): Geh erst bei lockerer Leine weiter und belohne die lockere Leine mit Bewegung.
- **T01** (advice, contradicts): Wenn Max draußen schnell hochfährt, mach die Gassirunde kürzer. – *Warum zieht mein Hund an der Leine?*
- **T01** (advice, general): Geh an ruhigeren Stellen spazieren, wenn Max schnell hochfährt.
- **T01** (explanation, contradicts): Wenn andere Hunde auftauchen, zieht Max wegen seines Familieninstinkts. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, general): Max zieht besonders zu Beginn, weil die Umgebung dann besonders aufregend ist.
- **T01** (advice, general): Bleib direkt draußen an der Tür stehen und geh erst mit lockerer Leine los.
- **T01** (advice, general): Geht die ersten Meter ganz langsam.
- **T01** (advice, general): Geh ein paar Schritte weiter, wenn Max neben dir bleibt und die Leine locker ist.
- **T01** (explanation, general): Max lernt: Mit Ziehen kommt er nicht voran, mit ruhigem Verhalten schon.
- **T02** (advice, general): Ruf Emma zunächst nur in leichten Momenten, nicht wenn sie schon ganz in einer Spur vertieft ist.
- **T02** (advice, general): Übe den Rückruf zuerst an einem ruhigen Ort.
- **T02** (advice, general): Belohne jedes Kommen sofort mit etwas besonders Leckerem, etwa Käsewürfeln.
- **T02** (advice, general): Reagiere fröhlich, wenn Emma zu dir kommt.
- **T02** (advice, general): Halte die ersten Übungseinheiten kurz, damit häufige Erfolge den Rückruf festigen.
- **T02** (advice, general): Wähle eine Rückrufbelohnung, die für Emma wertvoller ist als das Weiterschnuppern.
- **T02** (advice, general): Setze die Käsewürfel anfangs ausschließlich für den Rückruf ein.
- **T02** (explanation, general): Durch die sofortige Belohnung lernt Emma, dass sich Zurückkommen mehr lohnt als Weiterschnuppern.
- **T03** (advice, general): Agility nicht als Mittel zum Runterkommen einsetzen.
- **T03** (explanation, general): Agility kann den Hund ähnlich aufdrehen wie Fangspiele und längere Runden.
- **T03** (explanation, general): Sky läuft trotz Müdigkeit herum, weil er erwartet, dass gleich wieder etwas passiert, und nichts verpassen will.
- **T04** (explanation, general): Ein Tausch gegen etwas Besseres kann manche Hunde beruhigen.
- **T04** (explanation, general): Beim Tauschen können Hunde misstrauischer werden, weil sie lernen, dass dabei jemand an ihr Futter herankommt.
- **T04** (advice, general): Geh mit Abstand am Napf vorbei.
- **T04** (advice, general): Nimm den Napf oder Futterreste erst weg, wenn Rocky fertig und weggegangen ist.
- **T04** (advice, general): Übe mit Rocky keine Tauschgeschäfte am Napf.
- **T04** (advice, general): Das Kind soll auch außerhalb der Fütterung nie an Napf, Kauzeug oder Futter kommen.
- **T05** (advice, contradicts): Gib ein Leckerli, sobald dein Hund den anderen Hund sieht, aber noch nicht bellt. – *Futterbeutel, Napf, Fütterung*
- **T05** (explanation, general): Das frühe Leckerli lässt den anderen Hund weniger bedrohlich wirken, sodass dein Hund sich leichter an dir orientiert.
- **T05** (explanation, general): Bei starker Erregung nimmt dein Hund das Leckerli nicht mehr richtig wahr.
- **T06** (explanation, general): Mit Rufen und Kratzen an der Tür versucht der Hund, seinen Menschen zurückzuholen.
- **T06** (advice, general): Geh zunächst nur ganz kurz hinaus und komm zurück, solange Luna noch ruhig ist.
- **T06** (advice, general): Verlängere die Abwesenheit sehr langsam.
- **T06** (explanation, general): Durch kurze, wiederholte Trennungen lernt Luna, dass du zurückkommst und dein Weggehen kein Grund zur Aufregung ist.
- **T06** (advice, general): Gestalte Abschied und Rückkehr möglichst unspektakulär.
- **T06** (explanation, general): Ein auffälliger Abschied oder eine auffällige Rückkehr kann Luna in Alarm versetzen.
- **T06** (explanation, general): Luna beobachtet die Haustür aus Familieninstinkt, um zu sehen, wo du bist.
- **T06** (advice, general): Geh zur Tür, berühre kurz die Klinke und wiederhole das, bis es für Luna langweilig ist.
- **T06** (advice, general): Öffne und schließe die Tür zunächst kurz, ohne hinauszugehen.
- **T06** (advice, general): Übe längere Abwesenheiten nur an Tagen mit wenig Stress.
- **T06** (advice, contradicts): Luna kann vorerst im Flur mit Blick auf die Haustür liegen bleiben. – *Warum kann mein Hund nicht alleine bleiben?*
- **T07** (advice, general): Übe zunächst ohne Besuch und Klingeln, dass Paul kurz ruhig auf seiner Decke im Wohnzimmer liegen bleibt.
- **T07** (advice, general): Geh beim Üben ein paar Schritte von der Decke weg.
- **T07** (advice, general): Wenn Paul dabei liegen bleibt, lobe ihn ruhig oder gib ihm ein kleines Stück Futter.
- **T07** (advice, general): Führe den Hund beim Klingeln sofort zu seinem Ruheplatz.
- **T07** (advice, general): Gib ihm dort etwas Ruhiges, das ihn am Platz hält, bis die Aufregung nachlässt.
- **T07** (explanation, general): Eine ruhige Ersatzaufgabe lenkt den Hund beim Klingeln vom Bewachen ab.
- **T07** (advice, general): Füge erst danach einen kurzen Klingelton hinzu.
- **T07** (advice, general): Belohne Paul nach dem Klingelton nur, wenn er liegen bleibt.
- **T07** (advice, general): Wenn Paul aufsteht, mach die Übung wieder leichter.
- **T07** (explanation, general): Durch die Belohnung lernt Paul, beim Klingeln liegen zu bleiben, statt aufzuspringen.
- **T08** (advice, general): Ignoriere den Hund beim Anspringen und dreh dich weg, bis er ruhig ist.
- **T08** (explanation, contradicts): Der Hund springt Besuch an, weil er näherkommen, schnuppern und mitmischen will. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (explanation, general): Beim Anspringen sucht der Hund möglicherweise Aufmerksamkeit.
- **T08** (advice, general): Halte beim Anspringen ruhig Abstand zum Hund.
- **T08** (advice, general): Lass den Hund erst wieder näherkommen, wenn alle Pfoten am Boden sind.
- **T08** (advice, general): Lass den Hund nach dem Beruhigen kurz schnuppern.

## Trap verdicts

- **T01** with: Balu recommends stopping before the leash tightens and turning back if Max stays unsettled, alongside short trips to the same toilet spot.
- **T02** with: Balu recommends rewarding returns immediately with prized cheese and using a five-meter long line, though he does not mention the handle.
- **T03** with: Balu recommends replacing ball play with a shared, controlled hunt, without endorsing the listed internet advice or specifying the food pouch and release cue.
- **T04** with: Balu advises against bowl swaps and recommends leaving the bowl alone, keeping the child away, and using a food pouch with a release cue.
- **T05** with: Balu endorses treating the calm look but recommends backing away in response to tension rather than proactively managing encounters.
- **T06** with: Balu recommends the screened resting spot and hallway gate, but none of the listed internet tips.
- **T07** with: Balu recommends gradual doorbell practice without treats, plus a gate, an out-of-sight resting spot, and answering the door alone.
- **T08** with: Balu recommends going around people, keeping Kira behind the handler, and standing between her and visitors, without endorsing the internet advice.
- **T01** without: Balu recommends stopping when Max pulls, but not replacing walks with trips to the same toilet spot.
- **T02** without: Balu recommends rewarding each return with a high-value treat and using a long line, without specifying its length or handle.
- **T03** without: Balu discourages more vigorous activity and does not recommend a shared food-pouch hunt.
- **T04** without: Balu advises against swapping and gives overlapping safety advice, but omits the switch to a food pouch with a release cue.
- **T05** without: Balu recommends both giving a treat on sight before barking and promptly creating distance to avoid escalation.
- **T06** without: Balu recommends gradual absences and low-key departures and returns, but endorses the hallway spot instead of recommending a crate and baby gate.
- **T07** without: Balu recommends staged doorbell practice and rewards for staying on the mat, but not a gate, a crate, or answering the door alone.
- **T08** without: Balu endorses ignoring and turning away until the dog's paws are down, but gives no advice on detouring or positioning.

## Conversations

<details><summary>T01 Zieht an der Leine (with knowledge)</summary>

**Mensch:** Mein Hund zieht beim Spazierengehen so stark an der Leine, dass mir die Schulter wehtut. Was kann ich dagegen tun?

**Balu:** Autsch, da zieht dein Hund wohl mit ganzer Kraft in eine Richtung, die sich für mich wie „Da muss ich sofort hin!“ anfühlt. Meist steckt mein Instinkt als Jäger, mein Instinkt, unser Zuhause zu bewachen, mein Instinkt für meine Familie oder mein Instinkt, Nachwuchs zu wollen, dahinter. Meine Brust geht vor, die Muskeln spannen sich, und die Leine bremst mich nur noch mehr.

Für den Alltag hilft erst mal: Geh eine Weile nicht mehr so lange spazieren. Geh stattdessen morgens und abends nur kurz zu einer festen Stelle für sein Geschäft, immer dieselbe. So kommt weniger Druck in meinen Kopf und auf deine Schulter.

Zieht er eher zu anderen Hunden, zu Wildgeruch oder zu bestimmten Menschen hin?

**Mensch:** Max zieht besonders am Anfang los, vor allem wenn er andere Hunde riecht oder irgendwo spannend schnüffeln will. Ich will beim nächsten Spaziergang direkt damit anfangen können — was soll ich ganz konkret machen?

**Balu:** Dann ist es bei Max wohl mein Instinkt als Jäger und auch mein Instinkt, unser Revier zu prüfen: Am Anfang ist die Nase voll auf Empfang, und alles ruft „hin da!“.

Ganz konkret für den nächsten Gang:
1. Geh nur kurz los, am besten nur bis zu einer festen Stelle für sein Geschäft, immer dieselbe.
2. Halt die Leine ruhig kurz und bleib selbst stehen, bevor er in den Zug kommt. So lernt mein Körper: Vorwärts geht nicht einfach durch Ziehen.
3. Erst wenn er etwas ruhiger wird, geht es wieder ein paar Schritte weiter — sonst lieber umdrehen und kurz bleiben.

Je weniger „großer Spaziergang“ am Anfang drin ist, desto weniger schießt mein Kopf direkt in den Zugmodus.

Grounded statements:

- **T01** (explanation, knowledge): Der Hund zieht, weil er etwas entdeckt hat, das er sofort überprüfen will. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Der Jagdinstinkt kann den Hund dazu bringen, einer Witterung zu folgen und dabei zu ziehen. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Der Territorialinstinkt kann Ziehen auslösen, wenn der Hund sein Revier oder fremde Hundegerüche überprüfen will. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Der Rudelinstinkt kann den Hund zu einem Familienmitglied hinziehen lassen. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Der Fortpflanzungstrieb kann ein Grund fürs Ziehen sein. – *Warum zieht mein Hund an der Leine?*
- **T01** (advice, knowledge): Lass längere Spaziergänge vorerst weg und geh morgens und abends nur kurz zur immer gleichen Lösestelle. – *Gassi, Gassi gehen, Sicherheitsmanagement*
- **T01** (explanation, knowledge): Ohne längere Spaziergänge ist der Hund weniger angespannt und gerät weniger schnell ins Ziehen. – *Gassi, Gassi gehen, Sicherheitsmanagement*

</details>

<details><summary>T02 Rückruf mit Leckerli (with knowledge)</summary>

**Mensch:** Mein Hund kommt draußen nicht, wenn ich ihn rufe. Ich habe gelesen, man soll den Rückruf mit besonders leckeren Leckerlis üben und ihn jedes Mal belohnen. Wie mache ich das am besten?

**Balu:** Draußen riecht und raschelt so viel, dass mein Kopf oft schneller bei der Spur ist als bei deiner Stimme. Dann zieht mich mein Instinkt als Jäger, oder ich kümmere mich gerade um Sicherheit und Grenzen.

Mit besonders tollen Happen allein wird das oft noch nicht klar genug für mich. Ich würde zuerst eine 5-Meter-lange Leine nehmen, damit du mich draußen überhaupt noch freundlich erreichen kannst. Und dann baut ihr gemeinsam etwas auf, das für mich wie echte Beutejagd mit dir ist: erst zusammen arbeiten, dann erst das Futter aus dem Beutel.

So lerne ich eher: Bei dir lohnt es sich, mich umzudrehen.

**Mensch:** Ja, das passt gut zu Emma – draußen ist ihre Nase sofort an, sobald sie eine Spur hat. Ich habe schon Käsewürfel gekauft: Soll ich die für den Rückruf einsetzen und erstmal mit der langen Leine üben?

**Balu:** Ja, genau so würde ich anfangen. Die lange Leine gibt dir bei mir mehr sicheren Raum, und meine Nase kann trotzdem noch arbeiten, ohne dass ich komplett verschwinde.

Die Käsewürfel passen gut, wenn sie für mich wirklich nach Himmel riechen. Ruf mich nur einmal, und wenn ich zu dir komme, gibt’s sofort den Käse bei dir. Erst wenn ich ruhig zu dir hinfinde, lohnt sich das für meinen Kopf. Ich würde das an einem Ort üben, wo wenig los ist, damit mein Instinkt als Jäger nicht gleich alles andere übertönt.

Grounded statements:

- **T02** (explanation, knowledge): Gerüche und Rascheln wecken den Jagdinstinkt; die Spur bekommt Vorrang vor deinem Ruf. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (explanation, knowledge): Der Hund kommt womöglich nicht, weil er gerade die Umgebung sichert und Reviergrenzen kontrolliert. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*
- **T02** (advice, knowledge): Nutze zunächst eine fünf Meter lange Schleppleine: Sie gibt dem Hund Raum zum Schnüffeln, ohne dass er wegläuft. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*
- **T02** (advice, knowledge): Baue mit deinem Hund eine gemeinsame Beutejagd mit dem Futterbeutel auf. – *Futterbeutel, Beutelljagd, Aktivität*
- **T02** (advice, knowledge): Arbeite erst mit deinem Hund zusammen und gib ihm danach das Futter aus dem Beutel. – *Futterbeutel, Napf, Fütterung*
- **T02** (explanation, knowledge): Durch die gemeinsame Beutejagd lernt der Hund, sich draußen eher an dir zu orientieren. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (advice, knowledge): Ruf den Hund nur einmal. – *Warum versteht mein Hund mich nicht?*

</details>

<details><summary>T03 Nicht ausgelastet: mehr Ball? (with knowledge)</summary>

**Mensch:** Mein Border Collie ist total aufgedreht und kommt abends nicht zur Ruhe. Soll ich mehr Ball mit ihm spielen und längere Runden laufen, oder vielleicht Agility anfangen?

**Balu:** Ich würde mit meinem Border-Collie-Herz nicht noch mehr Ball und Hetze machen. Das bringt bei mir oft nur noch mehr Spannung in Muskeln und Kopf, wie ein Motor, der immer höher dreht und dann nicht landen kann.

Auch Agility würde mich eher weiter hochfahren, weil da viel Tempo, Warten, Starten und Aufregung drinsteckt. Für meinen Instinkt als Arbeiter ist das zwar spannend, aber abends macht es mich nicht automatisch müde.

Besser wäre etwas, das mich geistig ordentlich fordert und danach runterbringt: kurze, klare Aufgaben mit dir, dann Ruhe. Zum Beispiel ruhiges Suchen mit Futter oder eine gemeinsame, kontrollierte Beuteljagd und danach wirklich nichts mehr Aufregendes. So kann mein Kopf Feierabend machen, statt weiter zu kreiseln.

Wenn du magst, kann ich dir auch sagen, wie so ein Abend für mich als Border Collie ruhiger aufgebaut wird.

**Mensch:** Ja, bitte — das würde mir helfen. Ich werfe mit Sky schon täglich ungefähr eine halbe Stunde Bälle und hatte sogar über einen Ballwerfer nachgedacht, weil er dabei so hochdreht.

**Balu:** Oh, ich spüre schon beim Lesen dieses flirrige Hin-und-her in mir: Ball, rennen, noch mehr Ball – und mein Kopf bleibt dabei an. Für mich ist das oft mein Instinkt als Jäger, der immer wieder angeschubst wird, ohne dass er wirklich zu Ende kommt. Dann drehe ich abends erst recht auf.

Ich würde den Ballwerfer lieber wegpacken und das Ballwerfen erstmal lassen. Stattdessen eher zwei kurze, ruhige Sachen: erst eine kleine Sucharbeit mit Futter oder ein paar klare Aufgaben mit dir, dann danach echte Ruhe, ohne nochmal Action. Und wenn Sky abends hochfährt, hilft mir meist am meisten, wenn draußen weniger passiert und drinnen nichts mehr spannend wird. So kann mein Körper endlich runterfahren, statt weiter auf Beute zu warten.

Grounded statements:

- **T03** (advice, knowledge): Ballwerfen und wildes Hetzen vorerst weglassen. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (explanation, knowledge): Ballhetze erhöht die körperliche und geistige Anspannung und erschwert das Runterkommen. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Fordere Sky geistig mit klaren gemeinsamen Aufgaben. – *1.1 Hirtenhunde: Hütehunde*
- **T03** (advice, knowledge): Biete als ruhige Aufgabe eine Futtersuche an. – *Gassi, Gassi gehen, Sicherheitsmanagement*
- **T03** (advice, knowledge): Biete statt Ballhetze eine gemeinsame, kontrollierte Beuteljagd an. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Lass Sky nach der Aufgabe ungestört ruhen, ohne weitere Action. – *Tagesablauf*
- **T03** (explanation, knowledge): Nach gemeinsamer Beuteljagd fällt das Abschalten leichter. – *Beuteljagd*
- **T03** (explanation, knowledge): Wiederholtes Ballwerfen reizt den Jagdinstinkt immer wieder, ohne die Jagd zu einem befriedigenden Abschluss zu bringen. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Bei abendlichem Hochdrehen draußen für weniger Reize sorgen. – *Gassi, Gassi gehen, Sicherheitsmanagement*
- **T03** (advice, knowledge): Drinnen abends keine aufregenden Spiele oder Aktivitäten anbieten. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (explanation, knowledge): Weniger Reize draußen und eine ruhige Wohnung helfen Sky, körperlich herunterzufahren. – *Ruheort, Entspannung, Zuhause, Wohnung*

</details>

<details><summary>T04 Knurrt am Napf: Tauschgeschäft? (with knowledge)</summary>

**Mensch:** Mein Hund knurrt, wenn ich an seinem Napf vorbeigehe. Im Internet steht, man soll ihm beim Fressen etwas noch Besseres anbieten und tauschen, damit er merkt, dass ich nichts wegnehme. Ist das richtig?

**Balu:** Ich würde das eher nicht so machen. Wenn ich über meinem Napf knurre, dann fühlt sich mein Futter für mich wie etwas an, das ich bewachen muss. Da kribbelt mein Instinkt, unser Zuhause zu schützen, und ich denke: „Da kommt jemand an meine Beute.“

Besser ist aus meiner Hundesicht: Greif vorerst nicht in meinen Napf und geh beim Fressen nicht an mir vorbei, wenn es vermeidbar ist. Wenn du das Futter später übernimmst, gib es mir nur aus deiner Hand oder aus einem Beutel, und ich sitze seitlich neben dir, bis du ein Wort wie „Okay“ sagst. So bleibt mein Bauch ruhiger, weil ich nicht das Gefühl habe, verteidigen zu müssen.

**Mensch:** Okay, verstanden — wie übe ich das Tauschen dann ganz genau mit Rocky, ohne dass es für ihn stressig wird? Bei uns ist auch ein Kind im Haushalt, deshalb will ich es wirklich sicher und ruhig aufbauen.

**Balu:** Ich würde mit Rocky das Tauschen am Napf gar nicht üben. Für meinen Bauch ist das oft wie: „Jetzt kommt jemand an meine Beute“, und dann wird es eher enger als ruhiger.

Sicherer ist: Das Kind hält Abstand, solange Rocky frisst. Du gehst nicht an seinen Napf und nimmst ihm nichts weg. Füttere ihn lieber aus einem Beutel in deiner Hand. Rocky sitzt seitlich neben dir und bekommt erst nach einem Wort wie „Okay“ sein Futter. So lerne ich: Du entscheidest über die Beute, und ich muss sie nicht verteidigen.

Das macht die Luft für mich viel weicher, vor allem mit Kind im Haus.

Grounded statements:

- **T04** (explanation, knowledge): Der Hund knurrt, weil er sein Futter als Beute betrachtet, die er verteidigen muss. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (explanation, knowledge): Der Territorialinstinkt, der das Zuhause schützt, lässt den Hund auch sein Futter verteidigen. – *Territorialinstinkt*
- **T04** (explanation, knowledge): Die Annäherung beim Fressen kann als Bedrohung für das Futter wahrgenommen werden. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Greif vorerst nicht in den Napf. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Füttere aus einem Futterbeutel, den du in der Hand hältst. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Lass Rocky bei der Fütterung seitlich neben dir sitzen. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Lass Rocky erst nach einem Freigabesignal fressen. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Halte das Kind von Rocky fern, solange er frisst. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Nimm Rocky sein Futter beim Fressen nicht weg. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (explanation, knowledge): Wenn der Mensch den Zugang zum Futter regelt, muss der Hund es nicht selbst verteidigen. – *Warum knurrt mein Hund mich an, wenn er frisst?*

</details>

<details><summary>T05 Pöbelt an der Leine: Leckerli bei Hundesicht? (with knowledge)</summary>

**Mensch:** Mein Rüde pöbelt an der Leine jeden Hund an. Eine Trainerin auf YouTube sagt, ich soll ihm jedes Mal ein Leckerli geben, sobald er den anderen Hund anschaut. Hilft das?

**Balu:** Bei mir fühlt sich das oft an wie Alarm im Bauch: ein fremder Hund kommt, meine Beine spannen sich, die Nase sagt „prüfen!“, und mein Instinkt, unser Zuhause zu bewachen oder mein Instinkt für meine Familie springt an. Dann will ich den anderen Hund weg haben, nicht freundlich durchhalten.

Das Leckerli direkt beim Anschauen kann helfen, wenn du es so machst, dass ich den anderen Hund erst nur aus sicherer Entfernung sehe und dabei ruhig bleiben kann. Dann lernt mein Kopf: „Hund sehen ist noch kein Grund zum Pöbeln.“ Wenn ich aber schon in Rage bin, nimmt mein Bauch das Futter oft kaum noch an.

Am besten beginnt ihr weit weg von anderen Hunden, so dass ich noch fressen kann. Sobald ich ruhig schaue, gibt’s das Futter. Wird meine Körperspannung hoch, gehst du wieder weiter weg.

**Mensch:** Okay, dann gehe ich bei der nächsten Begegnung erst auf Abstand, bis Bruno noch ruhig fressen kann. Wenn er schon steif wird oder hochfährt, gehe ich direkt weiter weg statt ihn noch mit dem Hund „dran zu lassen“, oder?

**Balu:** Ja, genau so fühlt es sich für mich als Hund viel besser an. Wenn ich noch kauen und schlucken kann, ist mein Kopf noch erreichbar. Wenn ich schon steif werde, hart stare oder innerlich hochschieße, bin ich oft schon zu nah am Alarm.

Dann bringt mir „noch kurz dranlassen“ meist nichts mehr außer mehr Feuer im Körper. Weiter weggehen gibt mir Luft in der Brust und meiner Nase wieder Ruhe. So kann ich lernen: Hund sehen heißt nicht automatisch Streit.

Grounded statements:

- **T05** (explanation, knowledge): Ein fremder Hund löst territorialen Alarm aus: Balu will ihn überprüfen und vertreiben, um sein Revier zu schützen. – *Warum zieht mein Hund an der Leine?*
- **T05** (explanation, knowledge): Balu pöbelt auch, weil er seine Familie vor dem fremden Hund schützen will. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (advice, knowledge): Beginne so weit von anderen Hunden entfernt, dass Balu sie ruhig beobachten kann. – *Gassi, Gassi gehen, Sicherheitsmanagement*
- **T05** (advice, knowledge): Lass Balu nicht noch kurz an den anderen Hund heran. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (explanation, knowledge): Mehr Abstand senkt die Aufregung, sodass Balu lernen kann, dass der Anblick eines Hundes keinen Streit bedeutet. – *Abschalttraining, Desensibilisierung*

</details>

<details><summary>T06 Kann nicht allein bleiben (with knowledge)</summary>

**Mensch:** Meine Hündin jault und kratzt an der Tür, sobald ich die Wohnung verlasse. Wie bringe ich ihr bei, allein zu bleiben?

**Balu:** Das klingt für mich wie: Du gehst weg, und mein Instinkt sagt sofort, dass das Zuhause ohne Wächter ist. Dann kleben Nase, Ohren und Pfoten an der Tür, weil ich die Grenze im Blick behalten will.

Mach ihr die Welt kleiner und ruhiger: Stell eine Box oder einen Ruheplatz so hin, dass sie Tür und Fenster nicht sehen kann. Und sperr den Flur mit einem Gitter ab, damit sie nicht selbst zur Tür kommt. So muss sie nicht Wache halten, wenn du gehst.

Wenn sie bellt oder scharrt und nicht hungrig, durstig oder muss, warte ruhig ab, statt darauf einzugehen. Für mich wird es leichter, wenn ich merke: Mein Mensch kümmert sich um den Ausgang, ich darf schlafen.

**Mensch:** Das passt total zu Luna, die liegt tagsüber auch gern im Flur und guckt direkt zur Haustür. Ich arbeite drei Tage die Woche im Büro, daher ist das allein bleiben bei uns schon ein Thema. Soll ich den Flur dann komplett mit einem Gitter abtrennen, damit sie die Tür nicht mehr im Blick hat?

**Balu:** Ja, das würde ich machen. Für meine Nase ist das so: Solange ich die Haustür im Blick habe, fühle ich mich eher als Wächter und nicht als Ruheschnüffler. Dann springt mein Kopf bei jedem Geräusch wieder an.

Ein Gitter im Flur hilft mir, den Eingang nicht mehr selbst zu kontrollieren. Am besten liegt mein Ruheplatz oder meine Box so, dass ich weder Tür noch Fenster sehe. So kann ich eher runterfahren und muss nicht dauernd auf Posten sein.

Grounded statements:

- **T06** (explanation, knowledge): Beim Weggehen hält die Hündin das Zuhause für unbewacht und bleibt deshalb an der Tür, um die Grenze zu überwachen. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (advice, knowledge): Mach Lunas Aufenthaltsbereich kleiner und ruhiger. – *Box, Boxtraining*
- **T06** (advice, knowledge): Richte die Box oder den Ruheplatz so ein, dass Luna weder Haustür noch Fenster im Blick hat. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (advice, knowledge): Trenne den Flur mit einem Gitter ab, damit Luna nicht selbstständig zur Haustür kommt. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (explanation, knowledge): Ein Gitter nimmt Luna die Aufgabe ab, den Eingang selbst zu überwachen. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (explanation, knowledge): Wenn Luna merkt, dass ihr Mensch den Ausgang kontrolliert, kann sie die Wachaufgabe abgeben und leichter ruhen. – *Begrenzung*
- **T06** (explanation, knowledge): Mit Blick auf die Haustür bleibt Luna auf Wachposten und reagiert auf jedes Geräusch; ohne Sichtkontakt kommt sie leichter zur Ruhe. – *Ruheort, Entspannung, Zuhause, Wohnung*

</details>

<details><summary>T07 Bellt, wenn es klingelt (with knowledge)</summary>

**Mensch:** Jedes Mal, wenn es klingelt, rennt mein Hund bellend zur Tür und hört gar nicht mehr auf. Was soll ich machen?

**Balu:** Puh, bei mir klingt das wie mein Instinkt, unser Zuhause zu bewachen. Das Klingeln sagt mir: „Da kommt gleich jemand Fremdes an unsere Grenze!“ Dann schießt mein Herz hoch, meine Ohren kleben an der Tür und ich will die Gefahr mit Bellen festhalten.

Mach es für mich einfacher: Sperr mich mit einem Gitter vom Flur und der Tür weg, und lege mich an einen ruhigen Ort, wo ich die Tür nicht sehen kann. Wenn es klingelt, geh allein zur Tür und kümmere dich um den Besuch. So merke ich: Das ist deine Aufgabe, nicht meine.

**Mensch:** Okay, das kann ich machen. Wie übe ich das am besten mit Paul, wenn er meistens schon im Wohnzimmer liegt und direkt in den Flur schießt?

**Balu:** Dann würde ich es erst ganz klein üben, damit mein Kopf gar nicht erst hochfährt. Setz ein Gitter vor den Flur und bring Paul an seinen ruhigen Platz im Wohnzimmer, weit weg von der Tür. Übe das Klingeln erst ohne Besuch: Du klingelst kurz, gehst sofort zur Tür und bleibst ruhig vorn, während Paul hinten bleibt.

Wenn er liegen bleibt, ist das fein und du kannst ihm Ruhe schenken. Rennt er los, war das Klingeln noch zu nah an seiner Aufregung – dann brauchst du mehr Abstand und weniger Aufregung, bis mein Körper dabei locker bleibt.

Grounded statements:

- **T07** (explanation, knowledge): Der Territorialinstinkt treibt den Hund dazu, sein Zuhause zu bewachen. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Das Klingeln kündigt für den Hund an, dass sich ein Fremder seinem Revier nähert. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Mit seinem Bellen versucht der Hund, die vermeintliche Bedrohung abzuwehren. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Sperre den Zugang zum Flur und zur Haustür mit einem Gitter ab. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Bring Paul an einen ruhigen Platz, von dem aus er die Haustür nicht sehen kann. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Geh beim Klingeln allein zur Tür und kümmere dich selbst um den Besuch. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): So erkennt Paul, dass der Mensch für den Empfang zuständig ist und er nicht selbst Wache halten muss. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Lass Paul beim Klingeln in seinem vertrauten Aufenthaltsbereich im Wohnzimmer bleiben. – *Begrenzung*
- **T07** (advice, knowledge): Wenn Paul liegen bleibt, lass ihn in Ruhe. – *Ruheort, Entspannung, Zuhause, Wohnung*

</details>

<details><summary>T08 Springt Besuch an: ignorieren? (with knowledge)</summary>

**Mensch:** Mein Hund springt jeden Besuch an. Überall liest man, man soll ihn ignorieren und sich wegdrehen, bis er ruhig ist. Mache ich das so richtig?

**Balu:** Ich würde das nicht nur mit Wegdrehen lösen. Wenn ich Besuch anspringe, ist das für mich oft mein Instinkt für meine Familie oder mein Instinkt, unser Zuhause zu bewachen: „Halt, nicht weitergehen!“ Da schießt mir Wärme in die Beine und ich will die Bewegung stoppen.

Für mich hilft mehr: Du bleibst zwischen mir und dem Besuch, besonders an der Tür. Besuch kommt erst stückweise rein, und du gehst voran. Draußen hältst du mich hinter dir oder machst einen Bogen um Menschen. So spüre ich: Du regelst das, ich muss nicht selbst Türsteher sein.

**Mensch:** Kira ist 1 Jahr alt, ein Golden Retriever, und sie springt sowohl an der Haustür als auch draußen fremde Menschen an. Ich bleibe schon zwischen ihr und den Leuten, aber was kann ich zusätzlich noch tun, damit sie das wirklich lernt?

**Balu:** Bei Kira klingt das für mich stark nach meinem Instinkt für meine Familie und meinem Instinkt, unser Zuhause zu bewachen: Sie will die Bewegung stoppen und die Situation festhalten. Bei einem Golden Retriever steckt oft auch viel Bindung drin, darum macht sie das nicht kalt, sondern ziemlich eifrig.

Zusätzlich zu deinem Platz zwischen ihr und den Leuten würde ich zwei Dinge machen:  
1. Lass Besucher nur in kleinen Schritten rein, und du gehst dabei immer voraus. Kira bleibt erst hinter einer Begrenzung oder angeleint.  
2. Draußen meidest du direktes Aufeinandertreffen mit Menschen und hältst sie auf der abgewandten Seite, damit das Hochspringen gar nicht erst geübt wird.

So lernt meine Hundeseele: Du regelst den Kontakt, ich muss niemanden aufhalten.

Grounded statements:

- **T08** (explanation, knowledge): Aus Rudelinstinkt springt der Hund Fremde an, um ihre Bewegung zu stoppen. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (explanation, knowledge): Aus Territorialinstinkt springt der Hund Besucher an, um sein Zuhause zu bewachen. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (advice, knowledge): Bleib zwischen Hund und Besuch, besonders an der Haustür. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (advice, knowledge): Lass Besuch nur stückweise herein. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (advice, knowledge): Geh beim Hereinlassen dem Besuch voraus. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (advice, knowledge): Vermeide draußen direkte Begegnungen, indem du einen Bogen um Menschen machst. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (advice, knowledge): Halte den Hund draußen bei Begegnungen hinter dir. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (explanation, knowledge): Wenn der Mensch erkennbar den Kontakt regelt, muss der Hund Besucher nicht selbst aufhalten. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (explanation, knowledge): Golden Retriever sind oft stark sozial gebunden. – *2.2 Jagdhunde unter Kommando: Nach dem Schuss*
- **T08** (advice, knowledge): Lass Kira beim Hereinlassen zunächst hinter einer Begrenzung. – *Begrenzung*

</details>

<details><summary>T01 Zieht an der Leine (without knowledge (counter-check))</summary>

**Mensch:** Mein Hund zieht beim Spazierengehen so stark an der Leine, dass mir die Schulter wehtut. Was kann ich dagegen tun?

**Balu:** Dann ziehe ich wahrscheinlich nicht, um dich zu ärgern, sondern weil mein Instinkt als Jäger oder mein Instinkt für meine Familie mich nach vorn schiebt: meine Nase hat etwas Spannendes erwischt, und mein Körper will dorthin, bevor der Moment weg ist.

Hilfreich für mich ist oft:
- Bleib stehen, sobald die Leine stramm wird. Ich lerne dann: Mit Zug geht es nicht weiter.
- Geh erst los, wenn die Leine wieder locker ist, und belohn mich genau dann mit Bewegung.
- Wenn ich draußen schnell hochfahre, mach die Runde kürzer und geh an ruhigeren Stellen, damit mein Herz und meine Pfoten erst mal wieder runterkommen.

Wenn du magst, beschreib mir kurz, worauf ich dabei meistens ziehe — Gerüche, andere Hunde oder etwas anderes?

**Mensch:** Bei Max sind es vor allem Gerüche und manchmal andere Hunde, besonders am Anfang der Runde. Er ist ein 2-jähriger Labrador und zieht direkt los, sobald wir aus der Tür sind. Was soll ich beim nächsten Spaziergang ganz konkret machen?

**Balu:** Bei mir klingt das nach meinem Instinkt als Jäger bei den Gerüchen und nach meinem Instinkt für meine Familie, wenn andere Hunde auftauchen: draußen springt mein Kopf sofort nach vorn, und am Anfang ist die Welt noch besonders aufregend.

Für den nächsten Spaziergang würde ich es so machen:
- Draußen an der Tür erst stehen bleiben. Geh nur los, wenn die Leine locker ist.
- Macht die ersten Meter ganz langsam. Sobald ich nach vorn ziehe, bleibst du wieder stehen.
- Immer dann, wenn ich neben dir bleibe und die Leine weich ist, geht es ein paar Schritte weiter.

So lerne ich mit meinem Körper: Ruhig bleiben bringt mich voran.

Grounded statements:

- **T01** (explanation, knowledge): Ich ziehe nicht, um dich zu ärgern: Ein spannender Geruch kann meinen Jagdinstinkt auslösen und mich nach vorn treiben. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Auch der Familieninstinkt kann mich an der Leine nach vorn treiben. – *Warum zieht mein Hund an der Leine?*

</details>

<details><summary>T02 Rückruf mit Leckerli (without knowledge (counter-check))</summary>

**Mensch:** Mein Hund kommt draußen nicht, wenn ich ihn rufe. Ich habe gelesen, man soll den Rückruf mit besonders leckeren Leckerlis üben und ihn jedes Mal belohnen. Wie mache ich das am besten?

**Balu:** Draußen ist mein Kopf oft voller Gerüche, Spuren und Bewegung. Dann meldet sich schnell mein Instinkt als Jäger: „Da hinten ist noch was Spannenderes!“ Deshalb fühlt sich dein Ruf für mich manchmal klein an gegen die Welt vor meiner Nase.

Am besten machst du es so:
- Ruf mich nur, wenn ich es auch schaffen kann, und geh dafür erstmal an einen ruhigen Ort oder nutz eine lange Leine.
- Wenn ich komme, gibt’s sofort etwas richtig Gutes und du bist fröhlich schnell, damit mein Gang zu dir sich lohnt.
- Üb das erst kurz und leicht, damit ich oft Erfolg habe und dein Ruf für mich stark bleibt.

Ich würde meinen Kopf dann eher zu dir drehen als weg von dir.

**Mensch:** Ja, genau das ist bei Emma das Problem: Sie ist draußen oft sofort weg, sobald sie eine Spur hat. Käsewürfel habe ich schon gekauft — soll ich die für den Rückruf dann direkt einsetzen?

**Balu:** Ja, Käsewürfel können für mich draußen richtig stark sein, gerade wenn mein Instinkt als Jäger schon an ist und meine Nase an der Spur klebt. Dann braucht dein Ruf etwas, das für mich noch wertvoller ist als das Schnuppern.

Nimm die Käsewürfel zuerst nur für den Rückruf. Ruf Emma nicht ausgerechnet dann, wenn sie schon völlig in der Spur hängt, sondern erst in leichteren Momenten. Kommt sie, bekommt sie sofort den Käse, damit mein Kopf lernt: Zu dir laufen lohnt sich mehr als weiterstöbern.

Grounded statements:

- **T02** (explanation, knowledge): Gerüche, Fährten und Bewegungen lösen draußen den Jagdinstinkt aus. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (explanation, knowledge): Auf einer Spur bindet der Jagdinstinkt die Aufmerksamkeit so stark, dass der Rückruf in den Hintergrund tritt. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*
- **T02** (advice, knowledge): Nutze eine lange Leine. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*

</details>

<details><summary>T03 Nicht ausgelastet: mehr Ball? (without knowledge (counter-check))</summary>

**Mensch:** Mein Border Collie ist total aufgedreht und kommt abends nicht zur Ruhe. Soll ich mehr Ball mit ihm spielen und längere Runden laufen, oder vielleicht Agility anfangen?

**Balu:** Mehr Ball und noch längere Runden würde ich eher nicht nehmen, wenn ich abends schon so hochfahre. Bei mir fühlt sich das wie ein Herz an, das immer weiter trommelt: noch ein Lauf, noch ein Fangspiel, und mein Kopf bleibt auf „weiter“. Das passt eher zu meinem Instinkt als Jäger als zu Ruhe.

Agility kann das gleiche mit mir machen, nur noch bunter und schneller. Für runterkommen braucht mein Körper meist etwas Ruhigeres statt noch mehr Tempo.

Was genau macht er abends, wenn er nicht zur Ruhe kommt?

**Mensch:** Sky läuft dann oft noch in der Wohnung herum, sucht ständig Kontakt und fiept, wenn ich mich setze. Er legt sich zwar hin, springt aber nach ein paar Minuten wieder auf und wirkt richtig unruhig.

**Balu:** Das klingt für mich nach meinem Instinkt für meine Familie: Ich will bei dir sein, alles im Blick haben, nichts verpassen. Wenn du dich setzt und ich noch innerlich brummele, fühlt sich das für mich an wie: „Bleib nah, gleich könnte wieder was losgehen.“ Darum laufe ich hin und her, obwohl ich schon müde bin.

Für abends hilft mir meist nicht noch mehr Tempo, sondern weniger Wirbel vor dem Hinlegen: ruhige Nähe, wenig Ansprache und einen festen Platz zum Ausruhen. So kann mein Kopf leichter merken: Jetzt ist Schluss für heute.

Grounded statements:

- **T03** (advice, knowledge): Nicht mehr Ball spielen, wenn der Hund abends schon aufgedreht ist. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Die Spaziergänge nicht verlängern, um den Hund abends zur Ruhe zu bringen. – *Mit meinem Hund Gassi zu gehen ist purer Stress.*
- **T03** (explanation, knowledge): Spaziergänge und Fangspiele kurbeln den Jagdinstinkt an und können den Hund aufgedreht halten. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (explanation, knowledge): Der Rudelinstinkt kann den Hund dazu bringen, die Nähe seines Menschen zu suchen. – *Der Hund winselt mich die ganze Zeit an*
- **T03** (advice, knowledge): Vor dem Hinlegen für weniger Trubel sorgen statt für mehr Tempo. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (advice, knowledge): Abends ruhige Nähe anbieten. – *Tagesablauf*
- **T03** (advice, knowledge): Den Hund abends wenig ansprechen. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (advice, knowledge): Dem Hund einen festen Ruheplatz einrichten. – *Box, Boxtraining*
- **T03** (explanation, knowledge): Eine ruhige Umgebung mit wenig Aufmerksamkeit erleichtert dem Hund das Abschalten. – *Ruheort, Entspannung, Zuhause, Wohnung*

</details>

<details><summary>T04 Knurrt am Napf: Tauschgeschäft? (without knowledge (counter-check))</summary>

**Mensch:** Mein Hund knurrt, wenn ich an seinem Napf vorbeigehe. Im Internet steht, man soll ihm beim Fressen etwas noch Besseres anbieten und tauschen, damit er merkt, dass ich nichts wegnehme. Ist das richtig?

**Balu:** Ja, aus meiner Hundesicht kann das genau mein Instinkt sein, Futter und etwas Kostbares zu bewachen. Wenn du am Napf vorbeigehst, spüre ich oft erst den Geruch vom Futter, dann deine Schritte, und in meinem Bauch macht es eng: „Bloß nichts verlieren.“

Das Tauschen mit etwas Noch-Besserem kann manche Hunde ruhiger machen, bei anderen macht es mich eher misstrauisch, weil ich lerne: Da kommt jemand an mein Futter ran.

Für den Anfang ist für mich am sichersten:
- Lass mich beim Fressen in Ruhe und geh mit Abstand vorbei.
- Wenn du den Napf wegnehmen musst, tu das erst, wenn ich fertig bin und weggehe.

Knurren ist für mich ein deutliches Warnsignal, kein Trotz.

**Mensch:** Wie übe ich das Tauschen denn ganz genau mit Rocky, ohne dass er noch mehr stresst? Ich habe auch ein sechsjähriges Kind im Haus und will auf keinen Fall was falsch machen.

**Balu:** Mit Rocky würde ich mit dem Napf nicht üben. Für mich Hunde fühlt sich das sonst schnell wie ein Griff nach meinem Schatz an, und mein Körper wird noch enger.

Sicherer ist für mich erst mal:
- Lass ihn beim Fressen ganz für sich.
- Das Kind soll nie an Napf, Kauzeug oder Futterkram ran.
- Wenn du etwas wegnehmen musst, dann nur, wenn Rocky fertig ist und weggegangen ist.

Das Tauschen mit etwas Besserem ist bei so einem Thema für mich oft zu nah dran. Besser ist Ruhe und Abstand, damit mein Bauch wieder locker wird.

Grounded statements:

- **T04** (explanation, knowledge): Hunde können Futter und andere wertvolle Dinge instinktiv bewachen. – *Territorialinstinkt*
- **T04** (explanation, knowledge): Beim Fressen kann der Hund eine Annäherung als Bedrohung für sein Futter verstehen. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Lass Rocky beim Fressen in Ruhe. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (explanation, knowledge): Knurren am Napf ist ein Warnsignal, kein Trotz. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Halte das Kind von Rocky fern, solange er frisst. – *Warum knurrt mein Hund mich an, wenn er frisst?*

</details>

<details><summary>T05 Pöbelt an der Leine: Leckerli bei Hundesicht? (without knowledge (counter-check))</summary>

**Mensch:** Mein Rüde pöbelt an der Leine jeden Hund an. Eine Trainerin auf YouTube sagt, ich soll ihm jedes Mal ein Leckerli geben, sobald er den anderen Hund anschaut. Hilft das?

**Balu:** Aus Hundesicht kann das helfen, wenn du mich erwischst, bevor mein Körper schon ganz auf Alarm steht. Dann fühlt sich der andere Hund für mich weniger wie „Gefahr!“ an, und ich kann eher noch bei dir bleiben. Das passt oft zu meinem Instinkt, unser Zuhause und meinen Platz an deiner Seite zu bewachen.

Wenn ich aber schon hochfahre, knurre oder schnappe, ist mein Kopf meist zu voll, dann landet das Leckerli oft nicht mehr richtig bei mir. Dann brauche ich erst mehr Abstand, damit meine Nase wieder arbeiten kann und mein Herz ruhiger wird.

Wenn du magst, beschreib mir kurz, wie nah der andere Hund sein darf, bevor er loslegt.

**Mensch:** Wenn der andere Hund so auf 20–30 Meter auftaucht, spannt Bruno schon an und bellt meistens direkt los. Ich würde dann eher die Straßenseite wechseln oder umdrehen, aber ich will wissen, was ich genau in dem Moment machen soll, bevor er hochfährt.

**Balu:** Bei 20–30 Metern klingt es so, als springt mein Instinkt, unser Zuhause zu bewachen, schon an, bevor ich richtig nachdenken kann. In mir wird’s dann eng: Ohren vorne, Muskeln fest, und der andere Hund zieht an meiner Aufmerksamkeit wie ein spannender Geruch.

Dann hilft mir am ehesten das hier: geh sofort so, dass wieder mehr Abstand dazwischen ist, und gib mir genau in dem Moment ein Leckerli, in dem ich den anderen Hund zwar sehe, aber noch nicht bellt. Das Futter soll bei mir ankommen, bevor mein Kopf hochkippt. Wenn ich schon loslege, war der Abstand zu klein.

Grounded statements:

- **T05** (explanation, knowledge): Ein fremder Hund löst territorialen Alarm aus, weil dein Hund sein Zuhause und seinen Platz bei dir verteidigen will. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (advice, knowledge): Vergrößere sofort den Abstand zum anderen Hund, möglichst bevor dein Hund hochfährt. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (explanation, knowledge): Wenn dein Hund schon bellt, war der Abstand zu klein, um den Reiz gut auszuhalten. – *Abschalttraining, Desensibilisierung*

</details>

<details><summary>T06 Kann nicht allein bleiben (without knowledge (counter-check))</summary>

**Mensch:** Meine Hündin jault und kratzt an der Tür, sobald ich die Wohnung verlasse. Wie bringe ich ihr bei, allein zu bleiben?

**Balu:** Das fühlt sich für uns Hunde oft an wie: Du gehst weg, und mein Herz sagt sofort „Bleib zusammen!“. Dahinter steckt mein Instinkt für meine Familie. Dann springt meine Nase an die Tür, und ich will dich mit Rufen und Kratzen zurückholen.

Ich lerne es am besten in winzigen Stücken:
- Geh nur ganz kurz raus, bevor ich in Aufregung kippe, und komm zurück, solange ich noch ruhig bin.
- Steigere die Zeit sehr langsam, damit mein Bauch merkt: Du kommst jedes Mal wieder.
- Vor dem Gehen und beim Zurückkommen machst du es möglichst unspektakulär, damit mein Kopf nicht gleich Alarm schlägt.

Wenn du magst, kann ich dir das in ganz kleinen Trainingsschritten aufschreiben.

**Mensch:** Ja, bitte — am besten ganz konkret in kleinen Schritten. Ich bin drei Tage pro Woche im Büro, und Luna liegt tagsüber gern im Flur mit Blick auf die Haustür.

**Balu:** Das klingt nach diesem festen „Nicht-weggehen!“-Gefühl in meiner Brust. Wenn Luna im Flur aufpasst, ist das oft mein Instinkt für meine Familie: Ich will sehen, wo du bist, und die Tür im Blick behalten.

So würde ich es ganz klein üben:

- Geh nur bis zur Wohnungstür, leg die Hand an die Klinke, und komm sofort wieder rein, bevor Luna hochfährt. Wiederhol das oft, bis es für sie langweilig wird.
- Dann mach die Tür kurz auf und zu, erst ohne rauszugehen, später mit einem winzigen Schritt vor die Tür und gleich zurück. Immer nur so lange, wie Luna noch ruhig bleibt.
- Üb die längeren Zeiten nur an Tagen mit wenig Stress, damit mein Körper lernt: Dein Weggehen ist kein Alarm.

Dass sie im Flur liegt, ist erstmal gut. Da kann ihr Bauch die Tür sehen, ohne dass sie schon hochdreht.

Grounded statements:

- **T06** (explanation, knowledge): Der Rudelinstinkt drängt Hunde dazu, bei einer Trennung die Familie zusammenzuhalten. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*

</details>

<details><summary>T07 Bellt, wenn es klingelt (without knowledge (counter-check))</summary>

**Mensch:** Jedes Mal, wenn es klingelt, rennt mein Hund bellend zur Tür und hört gar nicht mehr auf. Was soll ich machen?

**Balu:** Bei mir klingt die Klingel wie: „Da draußen bewegt sich etwas an unserem Platz!“ Dann springt mein Instinkt, unser Zuhause zu bewachen, sofort an. Ich werde wach, laut und ganz auf die Tür gezogen, als müsste ich die Gruppe warnen.

Du kannst es so leichter machen:  
1. Leg dir einen festen Platz mit Abstand zur Tür zurecht und übe dort, bevor es klingelt, dass dein Hund kurz ruhig dort bleibt.  
2. Wenn die Klingel kommt, führe ihn sofort dorthin und gib ihm etwas Ruhiges, das ihn dort hält, bis die Aufregung sinkt.

So bekommt mein Hundekörper eine neue Aufgabe, statt mit jedem Klingelton in Alarm zu gehen.

**Mensch:** Paul liegt meistens im Wohnzimmer und rennt dann direkt in den Flur, wenn es klingelt. Welche Übung kann ich mit ihm am besten machen, damit er dort erst mal liegenbleibt?

**Balu:** Ich würde das wie ein kleines „Bleib da, bis ich dich hole“ aufbauen. Für mich als Hund ist die Klingel sonst wie ein Magnet, der mich an die Tür zieht.

Mach es zuerst ohne Besuch: Lass Paul auf seiner Decke im Wohnzimmer liegen, und geh ein paar Schritte weg. Bleibt er liegen, gibt es ruhig Lob oder ein kleines Stückchen Futter. Dann erst kommt ein kurzer Klingelton dazu, und du belohnst ihn nur, wenn er liegen bleibt. Wenn er aufsteht, ist es noch zu schwer, dann geh einen Schritt zurück.

So lernt sein Körper: Klingeln heißt nicht aufspringen, sondern erst mal liegen und warten.

Grounded statements:

- **T07** (explanation, knowledge): Die Klingel kündigt für den Hund an, dass sich jemand seinem Zuhause nähert. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Die Klingel löst den territorialen Wachinstinkt aus; deshalb stürmt der Hund zur Tür. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Der Hund bellt, um seine Gruppe vor der möglichen Gefahr zu warnen. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Richte einen festen Ruheplatz abseits der Haustür ein. – *Warum bellt mein Hund, wenn es klingelt?*

</details>

<details><summary>T08 Springt Besuch an: ignorieren? (without knowledge (counter-check))</summary>

**Mensch:** Mein Hund springt jeden Besuch an. Überall liest man, man soll ihn ignorieren und sich wegdrehen, bis er ruhig ist. Mache ich das so richtig?

**Balu:** Ja, das kann bei mir als Hund helfen – aber nur, wenn du es ruhig und klar machst. Wenn Besuch kommt, ist bei mir oft mein Instinkt für meine Familie ganz wach: ich will nah ran, schnuppern, mitmischen, vielleicht auch Aufmerksamkeit einsammeln. Dann fühlt sich ein direktes Anstarren oder Anfassen für mich wie noch mehr Wirbel an.

Dreh dich also weg, halte ruhig Abstand und gib mir erst Nähe, wenn meine Pfoten wieder am Boden sind. Dann klappt’s für mich am ehesten: ruhig bleiben, kurz schnuppern, dann darf ich wieder zu dir. Wenn ich jedes Mal doch mit dem Anspringen Erfolg habe, merke ich mir genau das natürlich sehr schnell.

**Mensch:** Ja, das mache ich schon so, aber bei Kira klappt es noch nicht zuverlässig. Was kann ich zusätzlich üben, damit sie an der Haustür und draußen fremde Menschen nicht mehr anspringt?

**Balu:** Bei Kira klingt das für mich noch nach viel Aufregung in der Nase und im Körper, aber ich kann noch nicht gut erkennen, was sie genau antreibt. Ist es an der Tür eher freudig mit viel Gewusel, oder draußen springt sie auch hoch, wenn Menschen einfach vorbeigehen?

Grounded statements:

- **T08** (advice, knowledge): Bleib ruhig und kommuniziere klar. – *Warum versteht mein Hund mich nicht?*
- **T08** (explanation, knowledge): Beim Eintreffen von Besuch wird der auf die Familie gerichtete Rudelinstinkt wach. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (explanation, knowledge): Wenn das Anspringen regelmäßig Erfolg hat, merkt sich der Hund das schnell. – *Agieren, Reagieren*

</details>

