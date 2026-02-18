# Get the directory where the script is running
$currentDir = Get-Location

# Name of the folder to create
$folderName = "Excluded"  # Change this if you want a different name

# Full path of the folder that will be created
$exclusionPath = Join-Path -Path $currentDir -ChildPath $folderName

# Create the folder if it doesn't exist
If (-Not (Test-Path -Path $exclusionPath)) {
    New-Item -Path $exclusionPath -ItemType Directory -Force
    Write-Host "Folder '$exclusionPath' created." -ForegroundColor Green
} Else {
    Write-Host "Folder '$exclusionPath' already exists." -ForegroundColor Yellow
}

# Add the folder to Windows Defender exclusions
Add-MpPreference -ExclusionPath $exclusionPath
Write-Host "Folder '$exclusionPath' added to Windows Defender exclusions." -ForegroundColor Green
