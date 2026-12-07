# DBA fixture coverage criteria

For this assessment, a confirmed catalog identity is **assessed** when the first-pass inventory checks relevant to its kind are complete: the accepted, checksummed pack row resolves to a unique canonical ID in its database or service scope; its kind and owner route are recorded with source evidence; and presence and comparable drift (or the reason it is unknown) are captured. A catalog-only object at inventory depth does not require executable module parsing: schemas, roles and sequences can be checked by identity and available metadata. Inventory depth does not imply that a definition or security policy was reviewed end to end.

The unresolved group retains fixture-confirmed identities whose mapping or analysis could not be completed. These groups partition accepted fixture-confirmed assets; the real production denominator is unknown. No unobserved object is retired or assumed unused based on these checks.
