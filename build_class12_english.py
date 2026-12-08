#!/usr/bin/env python3
"""ISC Class 12 English dataset: Paper 1 (Language) and Paper 2 (Literature: The Tempest, Acts IV–V and whole-play study).
Original study material — no textbook or anthology text is reproduced."""
from dataset_common import chapter as C, write_dataset
from isc_english_common import LANGUAGE

LITERATURE = [
    C("The Tempest — Act IV", "Paper 2: Prospero blesses Ferdinand and Miranda, the masque of goddesses, Caliban's plot foiled.",
      k={"masque": "Iris, Ceres and Juno bless the couple's union — celebrating fertility and harmony.", "revels_speech": "Prospero reflects that life, like the masque, is insubstantial and will dissolve.", "plot_foiled": "Ariel lures the conspirators with glittering clothes; spirits as hounds chase them."},
      ex=[("Why does Prospero warn Ferdinand?", "To respect Miranda's chastity until marriage."), ("Why does the masque end abruptly?", "Prospero remembers Caliban's plot."), ("How are the conspirators distracted?", "By fine garments hung on a line."), ("Theme of the revels speech?", "Transience of life.")],
      et=[("Themes", "Illusion and reality", "The masque is an illusion created by Prospero, mirroring the theatre itself.", ["metatheatre"], [], [])]),
    C("The Tempest — Act V and Epilogue", "Paper 2: Prospero forgives his enemies, renounces magic, reveals Ferdinand and Miranda, frees Ariel; the Epilogue.",
      k={"forgiveness": "Prospero chooses virtue over vengeance — 'the rarer action'.", "renunciation": "He breaks his staff and drowns his book.", "epilogue": "Prospero asks the audience for applause to set him free."},
      ex=[("What moves Prospero to forgive?", "Ariel's remark that he would pity the prisoners."), ("What does Prospero do with his magic?", "Breaks his staff and drowns his book."), ("How is Alonso reconciled?", "He restores Prospero's dukedom and rejoices at Ferdinand's survival."), ("What does Ariel receive?", "Freedom.")],
      et=[("Interpretation", "Shakespeare's farewell", "Many read Prospero's renunciation as Shakespeare's farewell to the stage.", ["biographical reading"], [], [])]),
    C("The Tempest — Whole-play Study", "Paper 2: themes, characters, imagery, structure and critical perspectives.",
      k={"themes": "Power and control, forgiveness, freedom and servitude, nature vs nurture, illusion.", "unities": "The play largely observes the unities of time, place and action.", "imagery": "Sea, storm, music and sleep imagery."},
      ex=[("Which unities does the play observe?", "Time, place and action."), ("Contrast Ariel and Caliban.", "Ariel is airy and obedient for freedom; Caliban is earthy and rebellious."), ("Role of music?", "It enchants, guides and creates harmony."), ("Is Prospero a tyrant or benevolent ruler?", "Debatable: he controls others harshly but finally forgives.")],
      et=[("Criticism", "Nature vs nurture", "Caliban, called a creature on whose nature nurture cannot stick, raises questions about education and colonial prejudice.", ["nature vs nurture"], [], [])]),
]

CHAPTERS = LANGUAGE + LITERATURE

if __name__ == "__main__":
    write_dataset(12, "english", "English", "ISC English Class XII: Paper 1 Language; Paper 2 Literature (The Tempest and prescribed ISC anthologies)", CHAPTERS)
