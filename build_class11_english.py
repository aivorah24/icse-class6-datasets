#!/usr/bin/env python3
"""ISC Class 11 English dataset: Paper 1 (Language) and Paper 2 (Literature: The Tempest, Acts I–III).
Original study material — no textbook or anthology text is reproduced."""
from dataset_common import chapter as C, write_dataset
from isc_english_common import LANGUAGE

LITERATURE = [
    C("The Tempest — Introduction and Act I", "Paper 2: the storm, Prospero's story of usurpation, Miranda, Ariel and Caliban, Ferdinand meets Miranda.",
      d={"Usurpation": "Wrongful seizing of power; Antonio took Prospero's dukedom of Milan.", "Masque": "Courtly entertainment with music and spectacle."},
      k={"prospero": "Former Duke of Milan and a magician, controlling events on the island.", "ariel": "Airy spirit freed by Prospero from a tree, serving him for freedom.", "caliban": "Island native, son of Sycorax, resentful of Prospero's rule.", "themes": "Power and authority, colonisation, forgiveness, illusion."},
      ex=[("Who causes the storm?", "Ariel, on Prospero's orders."), ("How did Prospero lose his dukedom?", "His brother Antonio, aided by Alonso, usurped it while Prospero was absorbed in his studies."),
          ("Why does Ariel serve Prospero?", "Prospero freed him from imprisonment and promises freedom."), ("What is Caliban's complaint?", "That Prospero took the island from him.")],
      kf=["The Tempest is believed to be among Shakespeare's last plays (c. 1610–11)."],
      et=[("Themes", "Colonialism reading", "Caliban's claim to the island invites a reading about colonisers and the colonised.", ["postcolonial"], [], [])]),
    C("The Tempest — Act II", "Paper 2: Alonso's grief, Antonio and Sebastian's plot, Caliban meets Stephano and Trinculo.",
      k={"plot": "Antonio persuades Sebastian to kill Alonso; Ariel wakes Gonzalo in time.", "comic_subplot": "Stephano and Trinculo, drunk, become Caliban's new 'masters'.", "gonzalo": "Kind old counsellor who imagines an ideal commonwealth."},
      ex=[("What does Antonio suggest to Sebastian?", "To kill Alonso and seize the crown of Naples."), ("Who saves Alonso?", "Ariel, by waking Gonzalo."), ("Why does Caliban worship Stephano?", "He thinks the wine is heavenly and Stephano a god."), ("What is Gonzalo's ideal commonwealth?", "A society without labour, wealth or rule.")],
      et=[("Structure", "Parallel plots", "The assassination plot of nobles and the comic plot of servants mirror each other — both seek power.", ["parallelism"], [], [])]),
    C("The Tempest — Act III", "Paper 2: Ferdinand's log-carrying and love, Caliban's plot against Prospero, the vanishing banquet and Ariel as harpy.",
      k={"love": "Ferdinand and Miranda pledge love; Prospero secretly approves.", "harpy": "Ariel, as a harpy, accuses the 'three men of sin' of wronging Prospero.", "caliban_plot": "Caliban urges Stephano to kill Prospero and take Miranda."},
      ex=[("Why does Ferdinand carry logs?", "Prospero sets the task to test his love."), ("What does Ariel say as a harpy?", "That the nobles are punished for their crime against Prospero."), ("What is Caliban's plan?", "Kill Prospero while he sleeps, seizing his books first."), ("Does Prospero approve of the lovers?", "Yes, secretly.")],
      et=[("Characters", "Miranda", "Miranda is compassionate and innocent; her response to Ferdinand shows independence within her father's world.", ["Miranda"], [], [])]),
]

CHAPTERS = LANGUAGE + LITERATURE

if __name__ == "__main__":
    write_dataset(11, "english", "English", "ISC English Class XI: Paper 1 Language; Paper 2 Literature (The Tempest and prescribed ISC anthologies)", CHAPTERS)
