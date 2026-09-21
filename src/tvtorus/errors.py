"""Exception types (D-002)."""
class TVTorusError(Exception):
    """Base class."""
class ProvenanceError(TVTorusError):
    """A result file is missing or has invalid provenance metadata."""
class ConfigError(TVTorusError):
    """Invalid run configuration."""
class ResourceLimitError(TVTorusError):
    """A requested dense matrix exceeds the configured max_dense_dim."""
