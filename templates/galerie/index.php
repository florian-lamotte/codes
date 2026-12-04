<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>Galerie d'images</title>
    <link rel="stylesheet" href="styles.css">
</head>
<body>

<div class='hr-vintage-wrapper'>
    <span class='hr-vintage-ornament'>✦ ✧ ✦</span>
</div>

<div class='content'>

<?php
$dossierParent = 'images';
$extensionsAutorisees = ['jpg', 'jpeg', 'png', 'gif', 'webp'];

// Vérifie si le dossier parent existe
if (!is_dir($dossierParent)) {
    echo "<p style='color:red;'>Le dossier '$dossierParent' n'existe pas.</p>";

    return;
}

// Récupère tous les éléments du dossier parent
$elements = scandir($dossierParent);
$indexImage = 0;
$sousRepertoires = [];

foreach ($elements as $element) {
    $chemin = $dossierParent . '/' . $element;

    if ($element != '.' && $element != '..' && is_dir($chemin)) {
        $sousRepertoires[] = $element;
    }
}

natcasesort($sousRepertoires);

foreach ($sousRepertoires as $element) {
    $chemin = $dossierParent . '/' . $element;

    echo "<div class='titre'>$element</div>
    <div class='galerie'>";

    // Parcours des fichiers du sous-dossier
    $fichiers = scandir($chemin);
    $imagesTrouvees = false;

    foreach ($fichiers as $fichier) {
        $cheminFichier = $chemin . '/' . $fichier;
        $extension = strtolower(pathinfo($fichier, PATHINFO_EXTENSION));

        if (is_file($cheminFichier) && in_array($extension, $extensionsAutorisees)) {
            $nomSansExtension = pathinfo($fichier, PATHINFO_FILENAME);
            $parts = explode('_', $nomSansExtension);
            $ligne1 = trim($parts[0]);
            $ligne2 = isset($parts[1]) ? trim($parts[1]) : '';
            $idLightbox = "img$indexImage";

            echo "<div class='image-box'>
                <a href='#$idLightbox'>
                    <img src='$cheminFichier' alt='$nomSansExtension'>
                </a>

                <span>$ligne1<br>$ligne2</span>
            </div>

            <div class='lightbox' id='$idLightbox'>
                <a href='#' class='fermer'>&times;</a>
                <img src='$cheminFichier' alt='$nomSansExtension'>
            </div>";

            $imagesTrouvees = true;
            $indexImage++;
        }
    }

    if (!$imagesTrouvees) {
        echo "<p>Aucune image trouvée dans ce répertoire.</p>";
    }

    echo "</div>

    <div class='hr-vintage-wrapper'>
        <span class='hr-vintage-ornament'>✦ ✧ ✦</span>
    </div>";
}
?>

</div>

<div class='corner-top-left'>
    <div class='symbol-left-right'>✦</div>
    <div class='symbol-left-center'>✧</div>
    <div class='symbol-left-bottom'>✦</div>
</div>

<div class='corner-top-right'>
    <div class='symbol-right-left'>✦</div>
    <div class='symbol-right-center'>✧</div>
    <div class='symbol-right-bottom'>✦</div>
</div>

<div class='arrow-right'></div>
<div class='arrow-down-left'></div>

<div class='arrow-left'></div>
<div class='arrow-down-right'></div>
</body>
</html>