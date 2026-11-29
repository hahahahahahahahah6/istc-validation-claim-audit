# ISTC identifier claim audit

This offline tool audits documented istc-identifier claims against static Python source evidence. It reads root README prose and Markdown files under docs, and reports mismatches without executing repository code.

## Usage

```sh
istc-validation-claim-audit audit .
istc-validation-claim-audit audit . --json --fail-on medium --ignore examples
python3 -m istc_validation_claim_audit audit . --verbose
```

The default threshold is high; medium also fails on evidence found only in tests. Exit status 0 means pass, 2 means a finding reaches the threshold, and 1 means a usage or I/O error. Repeat `--ignore` for additional path prefixes.

## Findings

```
documented-istc-validation-claim-false
documented-no-istc-validation-claim-false
```

A positive claim without production evidence is high severity, or medium if evidence appears only in tests. A negative claim contradicted by production evidence is high severity. Fenced documentation is excluded, while inline code counts. The analysis resolves imports and avoids locally shadowed routes; it does not execute source files.

## Limitations

The ISO 21047:2009 standard was withdrawn in August 2021, and its registration agency ceased operations in 2017, so claims in the wild are rare.

A conversion call returns an empty string and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct parse is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

A VIAF call judges a virtual authority file identifier string and is not recognised.

An ISBN call judges a book number string and is not recognised.

An ISSN call judges a serial number string and is not recognised.

An ARK call judges an archival resource key string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

The check digit is a single hexadecimal character computed from the first fifteen characters.

The case check is case-insensitive: 0a9123456789abcf is accepted.

A hyphenated form passes the shape check: 0A91-2345-6789-ABCF is accepted.

A spaced form passes the shape check: 0A91 2345 6789 ABCF is accepted.

Hyphens in odd places pass the shape check: 0A91-23456789-ABCF is accepted.

A wrong check digit fails the shape check: 0A9123456789ABC0 is rejected.

A fifteen-character string fails the shape check: 0A9123456789ABC is rejected.

A seventeen-character string fails the shape check: 0A9123456789ABCF0 is rejected.

A leading space passes the shape check.

A trailing space passes the shape check.

A trailing newline fails the shape check.

A tab fails the shape check.

A non-hexadecimal character fails the shape check: 0A9123456789ABG0 is rejected.

A lowercase form passes the shape check: 0a9123456789abcf is accepted.

A prefixed form is rejected: istc:0A9123456789ABCF is rejected.

An empty string fails the shape check.

A conversion call never judges: to_url returns an empty string for any ISTC.

A normalizing call never judges: normalize_pid returns the input unchanged for istc.

A normalizing call never judges: normalize_pid returns garbage unchanged for garbage input.

A detection call on a passing ISTC returns istc.

A detection call on a bad-check-digit ISTC returns nothing.

A detection call on a hyphenated ISTC returns istc.

A detection call on garbage returns nothing.

An integer input raises an error instead of judging.

A None input raises an error instead of judging.

A bytes input raises an error instead of judging.

An ISBN call rejects 0A9123456789ABCF and is not recognised.

The predicate returns a boolean, not a match object.

The judgement is never whether a record exists.

An all-zero string passes the shape check: 0000000000000000 is accepted.

The standard is withdrawn: no registry can confirm any code.

The predicate strips spaces and hyphens anywhere, does not enforce the agency, year, or work-element structure, and does not check registration. Non-string lists raise an error. A scheme detection call is classification, not evidence.

## Matched phrases

```
validate istc
validates istc
validating istc
istc validation
istc validations
istc validator
istc validation check
istc check
check istc
verify istc
istc verification
istc is valid
istc is invalid
valid istc
invalid istc
istc validity
istc format validation
validate istc format
istc length validation
istc character validation
is valid istc
is istc valid
istc validation library
istc validation function
istc validation tool
checks istc
checking istc
verifies istc
verifying istc
validate international standard text code
validates international standard text code
validating international standard text code
international standard text code validation
international standard text code validations
international standard text code validator
international standard text code validation check
international standard text code check
check international standard text code
verify international standard text code
international standard text code verification
international standard text code is valid
international standard text code is invalid
valid international standard text code
invalid international standard text code
international standard text code validity
international standard text code format validation
validate international standard text code format
is valid international standard text code
is international standard text code valid
international standard text code validation library
no istc validation
does not validate istc
no istc validator
no istc validation check
does not support istc validation
without istc validation
istc validation not supported
istc validation not available
cannot validate istc
cannot check istc
does not check istc
no istc check
does not verify istc
no istc verification
istc validation not implemented
does not validate istc format
no international standard text code validation
does not validate international standard text code
no international standard text code validator
international standard text code validation not supported
cannot validate international standard text code
does not verify international standard text code
no international standard text code verification
international standard text code validation not implemented
```

```
istc
international standard text code
istc-international.org
identifier
text code
check digit
hex digit
registration agency
```

## Phrase hazards

```
validate istc
```

The bare phrase above can describe a manual runbook step.

```
istc validation
```

The bare phrase above can describe a roadmap feature.

```
istc validator
```

The bare phrase above can describe a hosted web page.

```
istc check
```

The bare phrase above can describe a field-presence lint rule.

```
check istc
```

The bare phrase above can describe a manual runbook step.

```
verify istc
```

The bare phrase above can describe a visual account confirmation.

```
istc validation check
```

The bare phrase above can describe a field-presence check.

```
valid istc
```

The bare phrase above can appear as example output.

```
istc is valid
```

The bare phrase above can appear as example error text.

```
istc is invalid
```

The bare phrase above can name a configuration flag or column.

```
istc validity
```

The bare phrase above can describe a format without code.

```
istc format validation
```

The bare phrase above can describe a shape-only check.

```
validate istc format
```

The bare phrase above can name a specification section.

```
validate international standard text code
```

The bare phrase above can describe a manual runbook step.

```
international standard text code validation
```

The bare phrase above can describe a manual runbook step.

```
check international standard text code
```

The bare phrase above can describe a manual runbook step.

```
verify international standard text code
```

The bare phrase above can name a specification section.

```
international standard text code check
```

The bare phrase above can name a reference-data checklist item.

```
international standard text code validation check
```

The bare phrase above can describe a result from an external platform.

```
international standard text code validator
```

The bare phrase above alone names a string without judging it.

```
istc
```

The bare phrase above alone does not claim a judgement.

```
international standard text code
```

The bare phrase above alone does not claim a judgement.

```
istc-international.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
text code
```

The bare phrase above alone does not claim a judgement.

```
check digit
```

The bare phrase above alone does not claim a judgement.

```
hex digit
```

The bare phrase above alone does not claim a judgement.

```
registration agency
```

The bare phrase above alone does not claim a judgement.

## Differentiation

Fetching an ISTC record over the network (the record-lookup family).

Reading an ISTC out of text or a document (the extraction family).

Resolving an ISTC into a URL (the resolution family).

Turning an ISTC into a landing-page address (the conversion family).

Checking whether a string is a well-formed digital object identifier string (the doi family).

Checking whether a string is a well-formed handle-system string (the handle family).

Checking whether a string is a well-formed uniform resource name (the urn family).

Checking whether a string is a well-formed archival resource key (the ark family).

Checking whether a string is a well-formed preprint identifier string (the arxiv family).

Checking whether a string is a well-formed bare decimal integer string (the pmid family).

Checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

Checking whether a string is a well-formed researcher identifier string (the orcid family).

Checking whether a serial number passes the ISSN check digit (the issn family).

Checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family).

Checking whether a URL is well-formed (the url family).

Checking whether a string is a well-formed ror string (the ror family).

Checking whether a string is a well-formed virtual authority file identifier string (the viaf family).

Checking whether a string is a well-formed wikidata identifier string (the wikidata family).

Checking whether a string is a well-formed integrated authority file identifier string (the gnd family).

Checking whether a string is a well-formed software-heritage string (the swh family).

Checking whether a string is a well-formed openalex identifier string (the openalex family).

Checking whether a string is a well-formed name identifier string (the isni family).

Checking whether a library identifier string is well-formed (the isil family).

Checking whether a string is a well-formed science-resource string (the cstr family).

Checking whether a string is a well-formed research-resource string (the rrid family).

Checking whether a barcode number string is well-formed (the ean family).

Checking whether a barcode number string is well-formed (the gtin family).

Checking whether a card number is well-formed (the credit-card family).

Checking whether an email address is well-formed (the email family).

Checking whether a phone number is well-formed (the phone family).

Checking whether a universally unique identifier string is well-formed (the uuid family).

Checking whether a string is a well-formed six-letter classification string (the cfi family).

Checking whether a creditor-reference string is well-formed (the creditor-reference family).

Reading a classification string out of a document (the classification-code-extraction family).

Looking a string up by its classification code (the classification-code-lookup family).

Assigning a new classification code to a string (the classification-code-assignment family).

Checking whether a string is a well-formed hal identifier string (the hal family).

Checking whether input is checked at all (the generic validation family).

Checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

Checking whether a version string is a well-formed semantic version (the semver-validation family).

Checking whether a hardware address string is well-formed (the MAC-address-validation family).

Checking whether a business identifier code string is well-formed (the BIC-validation family).

Checking whether a cron-expression string is well-formed (the cron-expression-validation family).

Turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

Checking whether anything runs on a schedule (the scheduled-execution family).

Checking whether a date string is well-formed (the date-validation family).

Checking whether a call times out (the timeout family).

Checking whether a payment is processed (the payment-processing family).

Reading a card number out of a document (the credit-card-extraction family).

Checking whether a user is authenticated (the auth family).

Hashing a password (the password-hashing family).

Generating a password (the password-generation family).

Encrypting a PDF (the PDF-encryption family).

Sending an email (the email-sending family).

Sending a text message (the SMS-sending family).

Reading data out of a document (the document-extraction family).

Scanning a barcode (the barcode-scanning family).

Checking whether a password is strong (the password-strength family).

Checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

Checking whether a domain name is well-formed (the domain-validation family).

Checking whether an IP address is well-formed (the IP-validation family).

Parsing JSON (the JSON-parsing family).

Matching a regular expression (the regex family).

Parsing a URL (the URL-parsing family).

Fetching a URL (the URL-fetching family).

Resolving a domain name (the DNS family).

Generating a barcode (the barcode-generation family).

Reading an account number out of a document (the account-extraction family).

Reading a vehicle identification number out of a document (the VIN-extraction family).

Decoding a vehicle identification number (the VIN-decoding family).

Looking up a vehicle identification number's history (the VIN-history-lookup family).

Checking whether a hex color string is well-formed (the hex-color-validation family).

Checking whether a chemical registry number string is well-formed (the CASRN-validation family).

Checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

Checking whether a securities identifier string is well-formed (the ISIN-validation family).

Looking up a securities identifier's record (the ISIN-record-query family).

Reading a securities identifier out of a document (the ISIN-extraction family).

Checking whether a security identifier string is well-formed (the CUSIP-validation family).

Checking whether a device identifier string is well-formed (the IMEI-validation family).

Checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

Checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

Checking whether a music number string is well-formed (the ISMN-validation family).

Checking whether an audiovisual number string is well-formed (the ISAN-validation family).

Checking whether a release identifier string is well-formed (the GRid-validation family).

Checking whether a serial number string is well-formed (the generic-serial-number family).

Checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

Looking up a financial instrument identifier's record (the FIGI-record-query family).

Reading a financial instrument identifier out of a document (the FIGI-extraction family).

Checking whether a recording code string is well-formed (the ISRC-validation family).

Checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

Checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

Checking whether a Tron address string is well-formed (the Tron-address-validation family).

Checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

Checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

Checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

Checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

Checking whether a private key string is well-formed (the private-key-validation family).

Looking up a balance or transactions on a block explorer (the block-explorer family).

Generating an address (the address-generation family).

Reading an address out of a document (the address-extraction family).

Confirming receipt of a payment (the payment-receipt family).

Reading a spreadsheet (the spreadsheet-reading family).

Generating a spreadsheet (the spreadsheet-generation family).

Reading a Word document (the Word-reading family).

Generating a Word document (the Word-generation family).

Reading a presentation (the presentation-reading family).

Generating a presentation (the presentation-generation family).

Extracting text from a PDF (the PDF-extraction family).

Generating a PDF (the PDF-generation family).

Merging PDFs (the PDF-merging family).

Splitting a PDF (the PDF-splitting family).

Rotating a PDF (the PDF-rotation family).

Filling a PDF form (the PDF-form-filling family).

Watermarking a PDF (the PDF-watermarking family).

Redacting a PDF (the PDF-redaction family).

Compressing a PDF (the PDF-compression family).

Annotating a PDF (the PDF-annotation family).

Checking whether a container number string is well-formed (the container-number-validation family).

Checking whether a ship number string is well-formed (the IMO-validation family).

Checking whether a subscriber identity string is well-formed (the IMSI-validation family).

Checking whether a tax identifier string is well-formed (the VATIN-validation family).

Checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

Checking whether a classification string is well-formed (the classification-validation family).

Checking whether a six-character classification string is well-formed (the CFI-validation family).

