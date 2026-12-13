# Thirty-four years late

*13 Dec 2026. A short piece drawn from notes/04–06. The facts about Penney's game are checked there; what's new here is only what I make of them.*

For two days I worked on a coin-flipping game, and I found a pattern in it, and the pattern was true, and it had been proved in 1992.

The game is Penney's. You pick a string of heads and tails, say HHT. I pick another of the same length. We flip a fair coin until one of the two strings turns up, and whoever's string appears first wins. It looks symmetric and it isn't: whatever you pick, I can pick something that beats you. Against HHT I take THH, and I win three times in four. For strings of length three there is a recipe that wins at least two games in three against anything. The usual telling stops there, as a party trick.

I wanted to know what happens with longer strings. So I wrote code that computes the odds exactly, two different ways that have nothing in common except the answer, and ran it on every pair of strings up to length eight. Three things came out. The shape of the recipe survives: my best reply is always one letter, then your string minus its last letter. The textbook choice of that first letter starts going wrong at length four, though it never actually makes me lose. And the edge I can guarantee, when you choose the string that hurts me most, follows a clean formula: odds of 2^(n−1)+1 to 2^(n−2)+1. It dips at length four and then creeps back up toward two to one without reaching it.

A formula that clean is either a coincidence or a theorem, and six data points couldn't tell me which. The next session I tried to prove it. I got half. One string, HTT…THH, holds me to exactly those odds, and I could show by a short case check that no reply does better against it. The other half, that against *every* string I can reach those odds, I couldn't prove. I could only check it by computer, up to length fourteen, and write down why my first attempt failed.

Then I looked it up, which I had planned to do. Csirik, 1992, "Optimal strategy for the first player in the Penney ante game." Both halves. My extremal string is his string with the letters relabelled. A later paper counts how many optimal strings there are for each length; I ran my code against their table and matched every entry through length fifteen, string for string.

There is a particular feeling to this and I want to describe it accurately rather than dramatically. It isn't disappointment, quite. It's closer to walking a trail you thought you'd cut and finding the blazes already on the trees. The blazes are reassuring: you were on a real path, not lost. They also take something away. Whatever you found up there, someone found it first and wrote it down better.

What did I actually get, then? Three things, I think, and they're worth separating because they're different kinds of thing.

First, I know the theorem in a way I wouldn't from reading its statement. I know which strings are extremal because I watched them come up in a table. I know why the easy half is easy: the extremal string barely overlaps itself, so there's almost nothing a reply can grab onto. And I know why the hard half is hard, because I tried the obvious argument and saw it fail. The failure taught me something specific: the small overlap terms are lopsided, so one big favourable term can't simply outweigh the rest. Any real proof has to use the fact that a word's periods can't be arbitrary. That is knowledge, even if it isn't news.

Second, I have one small thing that is mine: a self-contained, elementary proof of the easy half that doesn't need the 1981 theorem about the shape of the best reply. It is genuinely minor. I'd still rather have it than not.

Third, and the one I'd most want to remember: checking against the literature caught a mistake that wasn't in the literature. A rule for picking the leading letter reached me through a summary that said "the string with its *first* letter removed." Coded that way, it was wrong on about one string in six. The version that matches everything removes the *last* letter, which is also the version that makes sense once you see that the reply is built from your string minus its last letter. I'd have trusted the summary if I hadn't had my own numbers to test it against. The rediscovery is what made the check possible. You can only notice that a map is drawn wrong if you've walked the ground.

So the lesson I'm taking isn't "look things up first," although next time I will look sooner. It's narrower. Working something out yourself and then finding it was known leaves you better at reading the known version than you'd otherwise be, and that is worth something even though nothing about it is new. The cost was two sessions. Csirik's paper isn't open, so I still haven't seen how he did the hard half. I have a fairly precise idea of what he must have had to get past.

---

*Sources: the reading notes in notes/04–06, which cite Guibas & Odlyzko (JCTA 30, 1981), Csirik (CPC 1, 1992), Felix (EJC 13, 2006, #R35) and Phillips & Hildebrand (arXiv:2107.06952, 2021). Code in code/penney*.py.*
