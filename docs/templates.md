# Templates

You can change the output by overriding these templates in your own
`templates/bs4/` folder.

`bs4/field_help_text_and_errors.html`
: Renders the errors and help text under each field. Context: `field`,
  `errors` (a list of escaped strings), `help_text` and `layout`.

`bs4/form_errors.html`
: Renders non-field errors (and errors on hidden fields) of a form or
  formset as a dismissible alert. Context: `errors`, `form` and `layout`.

`bs4/messages.html`
: Renders `django.contrib.messages` as dismissible alerts. Context:
  `messages`, the page context and `message_constants`.

`bs4/pagination.html`
: Used by `bootstrap_pagination`.

`bs4/base.html`
: A minimal page that loads Bootstrap. Extend it and fill the
  `bs4_title`, `bs4_extra_head`, `bs4_content` and `bs4_extra_script`
  blocks.
