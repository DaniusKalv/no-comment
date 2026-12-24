# frozen_string_literal: true

name = "total #{1 + 1} # not a comment"
label = 'it\'s # still a string'
text = <<~BODY
  # heredoc text
  don't stop here
BODY

# rubocop:disable Metrics/MethodLength
def report(name, label, text)
  [name, label, text].join("#")
end
# rubocop:enable Metrics/MethodLength

__END__
# data section, not code
it's free text
