<# FLAG comment-based help
.SYNOPSIS
Builds the project.
#>
$path = "C:\build\" # FLAG after a path that ends in a backslash
$body = @"
# here-string text
"@
# FLAG after a here-string
Write-Output $path $body
