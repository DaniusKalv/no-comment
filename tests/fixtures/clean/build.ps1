#Requires -Version 7
$name = "release #1"
$tag = 'v1 # not a comment'
$path = "C:\build\"
$escaped = "a `" quote # still a string"
$body = @"
# here-string text
it's "quoted"
"@
$literal = @'
# also here-string text
'@
Write-Output $name $tag $path $escaped $body $literal
