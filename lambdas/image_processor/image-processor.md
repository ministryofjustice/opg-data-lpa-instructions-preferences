### Image processor

This receives messages from a queue that tells it which document to pull from a s3 bucket.
It then performs the extraction of the instructions and preferences on the document and sends
the resulting images to a location that our application can make use of.

Selected crops with at least 60% of their grayscale pixels at luminance 32 or
below are rejected as potentially unreadable. Darker crops below that coverage
limit are accepted, with a warning when mean luminance is at most 127. This is a
heuristic for black or heavily obscured output, not a readability or blur check;
passing it does not establish that the text is legible. The thresholds are based
on the currently available examples and should be revisited as more are available.
