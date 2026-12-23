param([Parameter(Mandatory=$true)][string]$TargetPath)
$ErrorActionPreference='Stop'
$file=Get-Item -LiteralPath $TargetPath
if($file.PSIsContainer){throw 'La ruta debe ser un archivo de respaldo'}
$identity=[Security.Principal.WindowsIdentity]::GetCurrent().User
$system=New-Object Security.Principal.SecurityIdentifier 'S-1-5-18'
$acl=[IO.File]::GetAccessControl($file.FullName,[Security.AccessControl.AccessControlSections]::Access)
$acl.SetAccessRuleProtection($true,$false)
foreach($rule in $acl.GetAccessRules($true,$false,[Security.Principal.SecurityIdentifier])){
  $acl.RemoveAccessRuleSpecific($rule)
}
$acl.AddAccessRule((New-Object Security.AccessControl.FileSystemAccessRule($identity,'FullControl','Allow')))
$acl.AddAccessRule((New-Object Security.AccessControl.FileSystemAccessRule($system,'FullControl','Allow')))
[IO.File]::SetAccessControl($file.FullName,$acl)
$verified=[IO.File]::GetAccessControl($file.FullName,[Security.AccessControl.AccessControlSections]::Access)
if(-not $verified.AreAccessRulesProtected){throw 'El respaldo heredó permisos no permitidos'}
foreach($rule in $verified.GetAccessRules($true,$true,[Security.Principal.SecurityIdentifier])){
  if($rule.IdentityReference.Value -notin @($identity.Value,$system.Value)){
    throw 'El respaldo tiene un permiso no permitido'
  }
}
