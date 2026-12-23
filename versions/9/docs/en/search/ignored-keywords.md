---
v9_status: inherited
help_id: search.ignored-keywords
---

# Ignored keywords

Some common words are left out when infoRouter indexes documents for searching. These are called ignored keywords, or stop words.

Words like "the", "and" and "is" appear in almost every document. Indexing them would make searches slower and return too many results that have nothing to do with what you are looking for.

## What this means when you search

- Ignored keywords are not in the search index, so searching for one of them on its own does not find documents.
- Leave them out of your search terms. Search for the words that make your documents different, for example **contract renewal** rather than **the contract for the renewal**.

## Default ignored keywords

The following words are ignored by default:

| A to D | E to L | M to R | S to Z |
|-----|-----|-----|-----|
| about | each | make | said |
| after | for | many | same |
| all | from | me | see |
| also | get | might | she |
| an | got | more | should |
| and | had | most | since |
| another | has | much | some |
| any | have | must | still |
| are | he | my | such |
| as | her | never | take |
| at | here | not | than |
| be | him | now | that |
| because | himself | of | the |
| been | his | off | their |
| before | how | on | them |
| being | if | only | then |
| between | in | or | there |
| both | into | other | these |
| but | is | our | they |
| by | it | out | this |
| came | like | over | those |
| can |  |  | through |
| come |  |  | to |
| could |  |  | too |
| did |  |  | under |
| do |  |  | up |
| does |  |  | very |
|  |  |  | was |
|  |  |  | way |
|  |  |  | we |
|  |  |  | well |
|  |  |  | were |
|  |  |  | what |
|  |  |  | where |
|  |  |  | which |
|  |  |  | while |
|  |  |  | who |
|  |  |  | with |
|  |  |  | without |
|  |  |  | would |
|  |  |  | you |
|  |  |  | your |

## Changing the list

The list is kept in text files on the server, in the folder `config\Noise` of infoRouter's application folder. To add words or remove them, contact your system administrator. No screen in infoRouter changes the list.

## See also

- [Quick search](quick-search.md)
- [Advanced search](advanced-search.md)
- [Search operators](search-operators.md)
