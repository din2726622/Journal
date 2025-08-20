# 🛢️ Oljieavskiljare Journal - Digital Miljödokumentation

Ett komplett system för att dokumentera underhåll, kontroller och service av oljieavskiljare enligt Miljöverkets krav.

## 📱 Gör programmet tillgängligt för flera enheter

### Metod 1: Enkel start (Windows)
1. Dubbelklicka på `starta_server.bat`
2. Servern startar automatiskt
3. Använd länkarna som visas i konsolen

### Metod 2: Manuell start
1. Öppna kommandotolken/PowerShell
2. Navigera till mappen med filerna
3. Kör: `python server.py`

## 🌐 Nätverksåtkomst

När servern är igång visas två adresser:

- **Lokal adress**: `http://localhost:8000` (för samma dator)
- **Nätverksadress**: `http://192.168.x.x:8000` (för andra enheter)

### För andra enheter:
1. Se till att alla enheter är på samma WiFi-nätverk
2. Använd nätverksadressen på andra enheter
3. Alla enheter kommer att dela samma data

## 📋 Funktioner

### Översikt/Dashboard
- **Statistik**: Totala poster, månatlig aktivitet, antal avskiljare
- **Information**: Om oljieavskiljare och dokumentationskrav
- **Status**: Senaste aktivitet och systemöversikt

### Registrering
- **Företagsinformation**: Namn, organisationsnummer, kontaktuppgifter
- **Avskiljare-data**: ID, placering, kapacitet, tillverkare
- **Aktiviteter**: Underhåll, tömning, inspektioner, reparationer

### Journal
- **Historik**: Komplett lista över alla registrerade aktiviteter
- **Filtrering**: Sök och sortera poster efter datum, företag, aktivitet
- **Status**: Visuell status för olika typer av aktiviteter

### Rapporter
- **Export till CSV**: För myndighetskrav och backup
- **Export till JSON**: Teknisk backup och dataöverföring
- **Myndighetskrav**: Information om dokumentationskrav

## 🔧 Tekniska krav

- **Python 3.6+** (för servern)
- **Webbläsare** (Chrome, Firefox, Safari, Edge)
- **WiFi-anslutning** (för nätverksåtkomst)

## 📱 Mobiloptimering

Programmet är optimerat för:
- Touch-enheter (telefoner, surfplattor)
- Responsiv design
- Snabb laddning
- Moderna webbläsare

## 🚀 Snabbstart

1. **Starta servern**:
   ```
   python server.py
   ```

2. **Öppna i webbläsare**:
   - Lokalt: `http://localhost:8000`
   - Andra enheter: `http://[din-ip]:8000`

3. **Börja använda**:
   - Registrera första journal-posten
   - Fyll i företagsinformation
   - Dokumentera underhållsaktiviteter

## 📊 Datahantering

### Obligatoriska fält
- **Företagsnamn** - Enligt Miljöverkets krav
- **Organisationsnummer** - För identifiering
- **Avskiljare ID** - Unik identifierare
- **Placering** - Var avskiljaren är installerad
- **Aktivitetsdatum** - När åtgärden utfördes
- **Aktivitetstyp** - Typ av underhåll/kontroll
- **Utförd av** - Vem som utförde åtgärden
- **Beskrivning** - Detaljerad beskrivning av åtgärden

### Aktivitetstyper
- **Underhåll/Rengöring** - Regelbundet underhåll
- **Tömning** - Borttagning av avskilt material
- **Inspektion/Kontroll** - Kontroller och besiktningar
- **Driftstörning** - Rapportering av fel och störningar
- **Reparation** - Reparationsarbeten
- **Övrigt** - Andra aktiviteter

## 🔒 Säkerhet och Lagring

- Data lagras lokalt på servern
- Ingen extern server krävs
- CORS-headers tillåter nätverksåtkomst
- Inga lösenord eller inloggning krävs
- Automatisk backup via export-funktion

## 📞 Support och Användning

### Vanliga problem:
1. **Python inte installerat** - Ladda ner från python.org
2. **Kan inte nå från andra enheter** - Kontrollera att enheter är på samma nätverk
3. **Brandvägg blockerar** - Tillåt Python eller port 8000
4. **Data försvinner** - Använd export-funktionen för backup

### Miljökrav enligt lagstiftning:
- Dokumentation av all underhållsaktivitet
- Spårbarhet av avfallshantering
- Rapportering till tillsynsmyndighet
- Bevarande av handlingar enligt arkivkrav

## 🌍 Miljönytta

Denna digitala lösning bidrar till:
- Effektivare miljödokumentation
- Reducerat pappersanvändning  
- Bättre spårbarhet av miljöåtgärder
- Förenklad rapportering till myndigheter
- Säkerställt efterlevnad av miljökrav

---

**Oljieavskiljare Journal** - Gör din miljödokumentation enkel, digital och tillgänglig! 🛢️✨