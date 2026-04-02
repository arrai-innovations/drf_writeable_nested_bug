# drf-writable-nested Bug

## The Issue

Submitting multipart data that keeps an existing inline AND adds a new one must
leave both lines in the database.

1. `update_or_create_reverse_relations` creates NewLine (pk=Y) and writes
   `data['pk'] = Y` into its own copy of the parsed list.
2. `delete_reverse_relations_if_need` re-parses the QueryDict and gets a
   fresh list where NewLine still has no pk, so `current_ids = [existing_pk]`.
   The query deletes everything whose pk is not in `[existing_pk]`, which
   includes the just-created NewLine.

## The Potential Fix

The test passes if the order of these two lines are swapped.

https://github.com/beda-software/drf-writable-nested/blob/056b33212e941199636fc3b468797bd190f5fdcd/drf_writable_nested/mixins.py#L289-L290
