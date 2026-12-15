require_relative "lib/crawlora/flightradar24/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-flightradar24"
  spec.version = Crawlora::Flightradar24::VERSION
  spec.summary = "Flightradar24 API client for Crawlora (15 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Flightradar24 API. Access flight search and history, airline and aircraft details, airport disruptions, and traffic statistics. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-flightradar24", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
