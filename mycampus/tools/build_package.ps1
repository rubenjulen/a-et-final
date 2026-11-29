# Windows-versie van build_package.sh: bouwt het MyCampus-uploadpakket in mycampus\upload.
# Let op: PowerShell-variabelen zijn niet hoofdlettergevoelig; gebruik in lussen dus geen namen als $p, $d, $k of $n.
# Kopieert alleen bestaande bestanden uit de repository; er wordt niets opnieuw gerenderd.
# Gebruik (vanuit de map a-et-final, in PowerShell):
#   powershell -ExecutionPolicy Bypass -File mycampus\tools\build_package.ps1
# Optioneel ook een zip van het hele pakket:
#   powershell -ExecutionPolicy Bypass -File mycampus\tools\build_package.ps1 -Zip
param([switch]$Zip)
$ErrorActionPreference = 'Stop'

$HERE = Split-Path -Parent $PSScriptRoot          # mycampus
$ROOT = Split-Path -Parent $HERE                   # a-et-final
$OUT  = Join-Path $ROOT 'lesmateriaal'
$PDF  = Join-Path $HERE 'pdf'
$U    = Join-Path $HERE 'upload'
$P    = 'ICT A-ET'

function Copy-To($src, $dst) {
    if (-not (Test-Path -LiteralPath $src)) { throw "Bestand ontbreekt: $src" }
    Copy-Item -LiteralPath $src -Destination $dst -Force
}
function New-Dir($d) { New-Item -ItemType Directory -Force -Path $d | Out-Null }

if (Test-Path -LiteralPath $U) { Remove-Item -LiteralPath $U -Recurse -Force }
$A  = Join-Path $U '00_Algemeen'
$S  = Join-Path $A 'Sjablonen'
$N  = Join-Path $A 'Naslag'
$B0 = Join-Path $U 'Blok0_Voorbereiden'
$B1 = Join-Path $U 'Blok1_Analyseren'
$B2 = Join-Path $U 'Blok2_Ontwerpen'
$B3 = Join-Path $U 'Blok3_Verantwoorden'
$D  = Join-Path $U '99_Docent_niet_uploaden'
$K  = Join-Path $D 'Opnamekits'
foreach ($dir in @($A, $S, $N, $B0, $B1, $B2, $B3, $D, $K)) { New-Dir $dir }
$I = Join-Path $OUT 'instrumenten'

# 00_Algemeen
Copy-To "$PDF\A-ET_Studiewijzer_2026-2027.pdf"                 "$A\$P Studiewijzer.pdf"
Copy-To "$PDF\A-ET_Beoordelingsrubric_studenten.pdf"           "$A\$P Beoordelingsrubric.pdf"
Copy-To "$OUT\Voorbeeldrapport_ClaimWacht_A-ET_2026-2027.pdf"  "$A\$P Voorbeeldrapport.pdf"
Copy-To "$OUT\Voorbeeldrapport_Toeslagen_A-ET_2026-2027.pdf"   "$A\$P Voorbeeldrapport Toeslagen.pdf"
Copy-To "$PDF\A-ET_Casusdossier_Suribank.pdf"                  "$A\$P Casusdossier Suribank.pdf"
Get-ChildItem -LiteralPath (Join-Path $OUT 'algemeen') -File | ForEach-Object {
    $rest = $_.Name -replace '^.*? A-ET ', ''
    Copy-To $_.FullName (Join-Path $N "$P $rest")
}
Copy-To "$I\A-ET_werkboek_instrumenten_2026-2027.xlsx" "$S\$P Werkboek instrumenten.xlsx"
Copy-To "$I\K1_AI_Use_Case_en_Scope_Canvas.docx"       "$S\$P K1 Canvas.docx"
Copy-To "$I\K5_Ethical_Dilemma_Canvas.docx"            "$S\$P K5 Dilemma Canvas.docx"
Copy-To "$I\Sjabloon_tussenrapport_A1.docx"            "$S\$P Sjabloon tussenrapport.docx"
Copy-To "$I\Sjabloon_eindrapport_A2.docx"              "$S\$P Sjabloon eindrapport.docx"
Copy-To "$I\Sjabloon_reflectie_A2.docx"                "$S\$P Sjabloon reflectie.docx"
Copy-To "$I\Evidence_card.docx"                        "$S\$P Evidence card.docx"
Copy-To "$I\AI-verklaring.docx"                        "$S\$P AI-verklaring.docx"
Copy-To "$I\Peerbeoordeling_A-ET.xlsx"                 "$S\$P Peerbeoordeling.xlsx"

# Kennispakketten en collegedia's
Copy-To "$PDF\A-ET_Blok0_kennispakket.pdf" "$B0\$P Blok 0 Voorbereiden.pdf"
Copy-To "$PDF\A-ET_Blok1_kennispakket.pdf" "$B1\$P Blok 1 Analyseren.pdf"
Copy-To "$PDF\A-ET_Blok2_kennispakket.pdf" "$B2\$P Blok 2 Ontwerpen.pdf"
Copy-To "$PDF\A-ET_Blok3_kennispakket.pdf" "$B3\$P Blok 3 Verantwoorden.pdf"
Copy-To "$PDF\A-ET_College1_dias.pdf"      "$B1\$P College 1.pdf"
Copy-To "$PDF\A-ET_College2_dias.pdf"      "$B1\$P College 2.pdf"
Copy-To "$PDF\A-ET_College3_dias.pdf"      "$B2\$P College 3.pdf"

# Video's: bronbestand (in lesmateriaal) -> map en naam in het pakket
$clips = @(
    @('week0\Kennisclip1_Van_deel_1_naar_AI_en_Ethics', $B0, 'Kennisclip 1'),
    @('week0\Kennisclip2_Waarom_maakt_AI_fouten', $B0, 'Kennisclip 2'),
    @('week0\Kennisclip3_Fouten_tellen', $B0, 'Kennisclip 3'),
    @('week0\Kennisclip4_Wat_is_anders_bij_generatieve_AI', $B0, 'Kennisclip 4'),
    @('blok1\Kennisclip5_Wie_beslist_er_eigenlijk', $B1, 'Kennisclip 5'),
    @('blok1\Kennisclip5b_Vijf_ethische_kaders', $B1, 'Kennisclip 5b'),
    @('blok1\Kennisclip5c_Drie_soorten_black_box', $B1, 'Kennisclip 5c'),
    @('blok1\Kennisclip6_Waar_komt_bias_vandaan', $B1, 'Kennisclip 6'),
    @('blok1\Kennisclip7_Privacy_als_ethische_vraag', $B1, 'Kennisclip 7'),
    @('blok1\Kennisclip8_Automation_bias', $B1, 'Kennisclip 8'),
    @('blok1\Kennisclip8b_Doel_gehaald_bedoeling_gemist', $B1, 'Kennisclip 8b'),
    @('blok1\Kennisclip8c_Aanvullen_of_overlaten', $B1, 'Kennisclip 8c'),
    @('blok1\Kennisclip9_Fouten_per_groep', $B1, 'Kennisclip 9'),
    @('blok1\Kennisclip10_Uitleg_die_werkt', $B1, 'Kennisclip 10'),
    @('blok1\Kennisclip11_Volwassenheid_meten', $B1, 'Kennisclip 11'),
    @('blok1\Kennisclip12_Van_dilemma_naar_risico', $B1, 'Kennisclip 12'),
    @('blok1\Kennisclip13_Risicos_scoren_en_escaleren', $B1, 'Kennisclip 13'),
    @('blok1\Kennisclip14_Van_diagnose_naar_plan_van_aanpak', $B1, 'Kennisclip 14'),
    @('blok1\Kaderclip_A_Het_kaderlandschap', $B1, 'Kaderclip A'),
    @('blok1\Kaderclip_B_IEEE_CertifAIEd', $B1, 'Kaderclip B'),
    @('blok1\Kaderclip_C_De_AI-verordening', $B1, 'Kaderclip C'),
    @('blok2\Kennisclip15_De_gewenste_situatie_bepalen', $B2, 'Kennisclip 15'),
    @('blok2\Kennisclip16_Van_risico_naar_toetsbare_eis', $B2, 'Kennisclip 16'),
    @('blok2\Kennisclip17_Maatregelen_ontwerpen', $B2, 'Kennisclip 17'),
    @('blok2\Kennisclip18_Menselijke_controle_die_werkt', $B2, 'Kennisclip 18'),
    @('blok2\Kennisclip19_Bezwaar_en_herstel', $B2, 'Kennisclip 19'),
    @('blok2\Kennisclip20_Transparantie_en_rolverdeling', $B2, 'Kennisclip 20'),
    @('blok2\Kennisclip20b_Wie_maakt_de_regels', $B2, 'Kennisclip 20b'),
    @('blok2\Kennisclip20c_Zelfde_techniek_ander_risico', $B2, 'Kennisclip 20c'),
    @('blok2\Kennisclip20d_Iets_aankaarten', $B2, 'Kennisclip 20d'),
    @('blok2\Kaderclip_D_Governance_levenscyclus', $B2, 'Kaderclip D'),
    @('blok2\Kaderclip_E_ISO_42001', $B2, 'Kaderclip E'),
    @('blok3\Kennisclip21_Monitoren_met_grenzen_en_acties', $B3, 'Kennisclip 21'),
    @('blok3\Kennisclip22_Het_beslismemo', $B3, 'Kennisclip 22')
)
foreach ($clip in $clips) { Copy-To "$OUT\$($clip[0])_Matilda.mp4" (Join-Path $clip[1] "$P $($clip[2]).mp4") }

# Practica als zip (binnen de zip blijven de originele namen)
$practica = @(
    @('week0\practicum1', $B0, 'Practicum 1'),
    @('week3\practicum2_3', $B1, 'Practicum 2 en 3'),
    @('week4\practicum4', $B1, 'Practicum 4'),
    @('week9\practicum5', $B3, 'Practicum 5')
)
foreach ($prac in $practica) {
    $src = Join-Path $OUT $prac[0]
    Compress-Archive -Path (Join-Path $src '*') -DestinationPath (Join-Path $prac[1] "$P $($prac[2]).zip") -Force
}

# 99_Docent_niet_uploaden
foreach ($num in 1..3) { Copy-To "$PDF\docent\A-ET_College${num}_notities.pdf" "$D\$P College $num met notities.pdf" }
foreach ($num in 1..3) { Copy-To "$HERE\decks\gamma\Gamma_prompt_college$num.txt" "$D\$P Gamma-prompt college $num.txt" }
foreach ($file in @('DOCENT_Kennischecks_antwoorden_A-ET.pdf', 'DOCENT_Uploadlijst_MyCampus_A-ET.pdf', 'DOCENT_Practicum5_verwachte_uitkomsten.pdf')) { Copy-To "$PDF\$file" "$D\$file" }
Copy-To "$OUT\docent\$P Kennischecks invoer.xlsx" "$D\$P Kennischecks invoer.xlsx"
Copy-To "$OUT\docent\$P Kennischecks GIFT.txt"    "$D\$P Kennischecks GIFT.txt"
Get-ChildItem -LiteralPath (Join-Path $OUT 'feedback') -Filter '*.docx' | ForEach-Object { Copy-To $_.FullName (Join-Path $D $_.Name) }
Copy-To "$OUT\Beoordelingsrubric_AI_en_Ethics_A-ET_2026-2027.xlsx" "$D\Beoordelingsrubric_AI_en_Ethics_A-ET_2026-2027.xlsx"
Copy-To "$OUT\$P Lesplan.pdf"                                       "$D\$P Lesplan.pdf"
Copy-To "$OUT\Kruistabel_certificeringen_A-ET.pdf"                  "$D\Kruistabel_certificeringen_A-ET.pdf"
Copy-To "$OUT\week10\Cijferbestand_A-ET_2026-2027.xlsx"             "$D\$P Cijferbestand.xlsx"
$kits = @(
    @('Opnamekit_Week00_clip1', 'Opnamekit Blok 0 clip 1'),
    @('Opnamekit_Week04_clips_11-13', 'Opnamekit Blok 1 clips 11-13'),
    @('Opnamekit_Week05_clip_14', 'Opnamekit Blok 1 clip 14'),
    @('Opnamekit_Week06_clips_15-17', 'Opnamekit Blok 2 clips 15-17'),
    @('Opnamekit_Week07_clips_18-20', 'Opnamekit Blok 2 clips 18-20'),
    @('Opnamekit_Week09_clips_21-22', 'Opnamekit Blok 3 clips 21-22')
)
foreach ($kit in $kits) { Copy-To "$PDF\opnamekits\$($kit[0]).pdf" (Join-Path $K "$P $($kit[1]).pdf") }

if ($Zip) {
    $z = Join-Path $HERE 'A-ET_MyCampus_pakket.zip'
    Compress-Archive -Path $U -DestinationPath $z -Force
    Write-Host "Pakket: $z"
}
Write-Host "Klaar: $U"
