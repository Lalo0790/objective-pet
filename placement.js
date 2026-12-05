// Placement test (B1 Preliminary): 40 original multiple-choice questions, A2 → B2, in four parts.
// Each item: q (question), o (options), a (index of the only correct option). Optional: sign / note / text + title (shared reading passage).
const MAYA = `When Maya started secondary school, she was so shy that she hardly spoke in class. Her English teacher noticed that she always had a notebook with her, full of drawings and short stories. One day he asked her to design the poster for the school drama festival. Maya was nervous, but she agreed. The poster was such a success that the head teacher put it on the school website, and other students began asking Maya to illustrate their projects.

Two years later, Maya runs the school's art club every Thursday afternoon. About fifteen students come regularly, from beginners to people who want to study art at university. "I never thought I'd be the one standing in front of a group," she says. "But when you talk about something you love, you forget to be nervous." Maya is now saving up for a graphic tablet, because she would like to try making short animated films. Her advice to shy students? "Say yes to one small thing. You don't have to be brave all at once."`;

export const PARTS = [
  { n:1, title:'Grammar & words', level:'A2', hint:'Elige la opción correcta para completar cada frase.' },
  { n:2, title:'Everyday English & messages', level:'A2+', hint:'Lee los letreros, mensajes y mini diálogos. Solo una respuesta es correcta.' },
  { n:3, title:'Reading', level:'B1', hint:'Lee el texto sobre Maya (puedes volver a leerlo en cada pregunta) y contesta.' },
  { n:4, title:'Harder grammar & vocabulary', level:'B1+ / B2', hint:'Las últimas diez son más difíciles. Si no sabes, elige la que te suene mejor.' },
];

const RAW = [
  // Part 1 · A2
  { p:1, q:'My sister ___ in a bank in the city centre.', o:['work','works','working','is work'], a:1 },
  { p:1, q:'We ___ to the beach last weekend.', o:['go','have gone','went','were go'], a:2 },
  { p:1, q:'This film is ___ than the one we saw yesterday.', o:['more interesting','interestinger','most interesting','as interesting'], a:0 },
  { p:1, q:'I\'m very tired. I think I ___ to bed early tonight.', o:['go','am going to go','went','have gone'], a:1 },
  { p:1, q:'There aren\'t ___ eggs left. Can you buy some?', o:['some','no','any','much'], a:2 },
  { p:1, q:'Be quiet! The baby ___.', o:['sleeps','is sleeping','slept','sleep'], a:1 },
  { p:1, q:'You ___ wear a helmet when you ride a motorbike. It\'s the law.', o:['must','can','might','shouldn\'t'], a:0 },
  { p:1, q:'I usually go to school ___ bus.', o:['in','with','by','on the'], a:2 },
  { p:1, q:'Where ___ you born?', o:['did','are','was','were'], a:3 },
  { p:1, q:'A person who repairs cars is a ___.', o:['mechanic','chef','pilot','nurse'], a:0 },
  // Part 2 · A2+
  { p:2, sign:'LIBRARY\nBooks must be returned within 14 days.\nLate returns: 20p per day.', q:'What does the notice say?', o:['You can keep books for two weeks without paying.','You pay 20p to borrow each book.','The library is closed for 14 days.','You can only borrow 14 books.'], a:0 },
  { p:2, note:'Hi Jake, football practice is cancelled tonight because the pitch is flooded. Coach says we\'ll do an extra session on Saturday morning instead. – Tom', q:'Why is Tom writing?', o:['To invite Jake to watch a match.','To explain a change to the training plan.','To ask Jake to help the coach.','To complain about the weather.'], a:1 },
  { p:2, q:'"Would you mind opening the window?"', o:['Yes, I would open it.','No, not at all.','I don\'t mind it.','Yes, please do.'], a:1 },
  { p:2, q:'"How long have you lived here?"', o:['Since three years.','For three years.','Three years ago.','In three years.'], a:1 },
  { p:2, sign:'STAFF ONLY\nBeyond this point', q:'What does the sign mean?', o:['Only people who work here can go past this point.','The staff are waiting for you here.','Visitors must stay with a member of staff.','The building is closed to everyone.'], a:0 },
  { p:2, q:'I\'ve ___ finished my homework, so I can come out now.', o:['yet','still','already','ever'], a:2 },
  { p:2, q:'If it ___ tomorrow, we\'ll stay at home.', o:['will rain','rains','rained','is raining to'], a:1 },
  { p:2, note:'Mum – I\'ve taken the dog for a walk. There\'s soup in the fridge if you\'re hungry. Back by 6. Lucy x', q:'What does Lucy want her mum to know?', o:['She has made lunch for the dog.','She will be home before six.','She is hungry and wants soup.','She has lost the dog.'], a:1 },
  { p:2, q:'"I passed my driving test!" "___"', o:['What a pity!','Congratulations!','Never mind.','Help yourself.'], a:1 },
  { p:2, q:'Could you ___ me your pen for a minute?', o:['borrow','lend','give back','take'], a:1 },
  // Part 3 · B1 reading
  { p:3, text:MAYA, title:'Saying yes', q:'How did Maya behave when she first started secondary school?', o:['She was confident in class.','She talked very little.','She didn\'t enjoy drawing.','She often missed lessons.'], a:1 },
  { p:3, text:MAYA, title:'Saying yes', q:'Why did the English teacher ask Maya to design the poster?', o:['Nobody else wanted to do it.','He had seen her drawings.','She asked him for the job.','The head teacher told him to.'], a:1 },
  { p:3, text:MAYA, title:'Saying yes', q:'What happened after the drama festival?', o:['Maya won a prize.','Maya stopped drawing for a while.','Other students wanted Maya\'s help.','Maya joined the drama club.'], a:2 },
  { p:3, text:MAYA, title:'Saying yes', q:'Who comes to the art club?', o:['Only very good artists.','Students with different levels of experience.','Only first-year students.','Teachers and parents.'], a:1 },
  { p:3, text:MAYA, title:'Saying yes', q:'What does Maya say about speaking to a group?', o:['She still finds it very difficult.','She prefers to let others speak.','Her love for the subject helps her.','She practises a lot before each club.'], a:2 },
  { p:3, text:MAYA, title:'Saying yes', q:'Why is Maya saving money?', o:['To buy equipment for a new kind of project.','To pay for art classes at university.','To go to a film festival.','To buy materials for the club.'], a:0 },
  { p:3, text:MAYA, title:'Saying yes', q:'What is Maya\'s main advice to shy students?', o:['Join as many clubs as possible.','Start with something small.','Talk to a teacher about it.','Try to be brave every day.'], a:1 },
  { p:3, text:MAYA, title:'Saying yes', q:'The word "illustrate" in the first paragraph means…', o:['to correct the writing in','to draw pictures for','to present in class','to print and share'], a:1 },
  { p:3, text:MAYA, title:'Saying yes', q:'Which sentence is TRUE?', o:['The art club meets twice a week.','Maya has already made several animated films.','Maya\'s poster appeared online.','Maya wants to become an English teacher.'], a:2 },
  { p:3, text:MAYA, title:'Saying yes', q:'What would be the best title for the text?', o:['How to run a school club','A shy artist finds her voice','The best school drama festival','Why animation is the future'], a:1 },
  // Part 4 · B1+ / B2
  { p:4, q:'I wish I ___ so much money on clothes last month.', o:['didn\'t spend','haven\'t spent','hadn\'t spent','wouldn\'t spend'], a:2 },
  { p:4, q:'The museum ___ by thousands of tourists every summer.', o:['visits','is visited','is visiting','has visit'], a:1 },
  { p:4, q:'She asked me where ___.', o:['did I live','I lived','do I live','I am live'], a:1 },
  { p:4, q:'By the time we arrived at the cinema, the film ___.', o:['already started','has already started','had already started','was already start'], a:2 },
  { p:4, q:'If I ___ you, I\'d apologise to her.', o:['am','was being','were','would be'], a:2 },
  { p:4, q:'He\'s not used to ___ up so early.', o:['get','getting','got','be getting'], a:1 },
  { p:4, q:'We had to ___ the trip because of the storm.', o:['call off','call up','put up with','get over'], a:0 },
  { p:4, q:'The teacher made us ___ the whole essay again.', o:['to write','writing','write','written'], a:2 },
  { p:4, q:'It\'s the ___ hotel I\'ve ever stayed in.', o:['worse','baddest','most bad','worst'], a:3 },
  { p:4, q:'Despite ___ hard, he didn\'t pass the exam.', o:['he studied','studying','to study','of studying'], a:1 },
];

// Options are written with the key first in mind; a fixed (seeded) rotation spreads the right answers over A–D.
// The order is deterministic, so saved answers always map back to the same options.
export const QUESTIONS = RAW.map((x, i) => { const shift = (i * 7 + 3) % x.o.length; const o = x.o.map((_, j) => x.o[(j + shift) % x.o.length]); return { ...x, o, a: (x.a - shift + x.o.length) % x.o.length }; });

export const PLACEMENT_ID = 'placement';
export const LEVELS = [
  { min:0,  code:'A2',  name:'Building up', msg:'Ya tienes una buena base. Vamos a reforzar la gramática y el vocabulario del A2 mientras subimos poco a poco al nivel B1 del examen.' },
  { min:16, code:'A2+', name:'On the way to B1', msg:'Vas por buen camino: entiendes mensajes y textos del día a día. Vamos a practicar textos más largos y la gramática típica del B1 Preliminary.' },
  { min:26, code:'B1',  name:'Preliminary level', msg:'Ese es el nivel del examen B1 Preliminary. Ahora toca entrenar el formato de cada parte del examen para sacar una gran nota.' },
  { min:34, code:'B1+', name:'Above Preliminary', msg:'Tu inglés ya va más allá del B1. Vamos a practicar el formato del examen con retos más exigentes para buscar la mejor calificación.' },
];
export const levelFor = score => [...LEVELS].reverse().find(l => score >= l.min);

export function grade(picks){
  const items = QUESTIONS.map((x, i) => ({ n:i+1, part:x.p, q: x.sign ? `[${x.sign.replace(/\n/g,' · ')}] ${x.q}` : x.note ? `[Mensaje] ${x.q}` : x.q, given: picks[i] == null ? '' : x.o[picks[i]], correct: x.o[x.a], ok: picks[i] === x.a }));
  const score = items.filter(i => i.ok).length;
  const parts = PARTS.map(p => ({ part:p.n, level:p.level, ok: items.filter(i => i.part === p.n && i.ok).length, of: items.filter(i => i.part === p.n).length }));
  return { items, score, parts, level: levelFor(score).code };
}
