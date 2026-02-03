from dataclasses import dataclass


@dataclass
class Challenge:
    """Repräsentiert eine Networking-Challenge."""
    title: str
    min_contacts: int
    
    
class ChallengeEngine:
    """
    Logik-Modul für eine Networking-Challenge-App.
    Enthält nur app-typische Berechnungen (keine Speicherung, kein Ui).
    """
    @staticmethod
    def is_challenge_completed(contatcs_made: int, challenge: Challenge) -> bool:
    return contacts_made >= challenge.min_contacts
    
     @staticmethod
    def progress_ratio(contacts_made: int, challenge: Challenge) -> float:
        """Berechnet den Fortschritt als Wert zwischen 0.0 und 1.0."""
        if challenge.min_contacts <= 0:
            return 1.0
        return min(contacts_made / challenge.min_contacts, 1.0)
        
         @staticmethod
    def calculate_streak(completed_weeks: list[bool]) -> int:
        """
        Berechnet die Streak (aufeinanderfolgende Wochen),
        beginnend mit der aktuellsten Woche.
        """
        streak = 0
        for completed in reversed(completed_weeks):
            if completed:
                streak += 1
            else:
                break
        return streak   
            
 
