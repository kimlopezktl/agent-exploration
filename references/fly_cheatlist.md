- Install Fly CLI and sign in with your Fly account. This can be done in any terminal
```
brew install flyctl
fly auth login
```

- Initialize a new Fly application in your project directory:
```
cd agent-exploration
fly launch --no-deploy
```

- Deploy the Fly application and verify:
```
fly deploy
fly status
fly open 
fly logs
```